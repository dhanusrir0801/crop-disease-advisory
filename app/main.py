import hashlib
import hmac
import os
import secrets
import traceback
import uuid
from datetime import timedelta, timezone
from pathlib import Path

from fastapi import Depends, FastAPI, File, Form, Request, UploadFile
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from starlette.middleware.sessions import SessionMiddleware

from . import ai, knowledge, weather
from .i18n import translate
from .db import Base, Detection, User, engine, get_db

BASE = Path(__file__).parent
UPLOADS = Path("uploads")
UPLOADS.mkdir(exist_ok=True)
CROPS = ["Tomato"]                       # add more crops when you train more models
IST = timezone(timedelta(hours=5, minutes=30))

Base.metadata.create_all(engine)         # creates the tables on first run

app = FastAPI(title="Crop Disease Advisory")
app.add_middleware(SessionMiddleware,
                   secret_key=os.environ.get("SECRET_KEY", "change-this-secret-key"),
                   max_age=60 * 60 * 24 * 7)
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
app.mount("/uploads", StaticFiles(directory=UPLOADS), name="uploads")
templates = Jinja2Templates(directory=BASE / "templates")
templates.env.filters["ist"] = lambda d: d.replace(tzinfo=timezone.utc).astimezone(IST).strftime("%d %b %Y, %I:%M %p")


# ---------- helpers ----------
def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.scrypt(password.encode(), salt=salt.encode(), n=2**14, r=8, p=1).hex()
    return f"{salt}${digest}"


def check_password(password: str, stored: str) -> bool:
    salt, digest = stored.split("$")
    test = hashlib.scrypt(password.encode(), salt=salt.encode(), n=2**14, r=8, p=1).hex()
    return hmac.compare_digest(test, digest)


def current_user(request: Request, db: Session):
    uid = request.session.get("uid")
    return db.get(User, uid) if uid else None


def lang_of(request):
    return request.session.get("lang", "en")


def T(request, text):
    """Translate one text into the visitor's language."""
    return translate(text, lang_of(request))


def page(request, name, user=None, status_code=200, **ctx):
    lang = lang_of(request)
    base = {"user": user, "lang": lang, "tr": lambda t: translate(t, lang),
            "info": lambda label: knowledge.info(label, lang)}
    return templates.TemplateResponse(request, name, {**base, **ctx}, status_code=status_code)


# ---------- public pages ----------
@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    return page(request, "home.html", current_user(request, db))


@app.get("/lang/{code}")
def set_language(request: Request, code: str):
    if code in ("en", "ta"):
        request.session["lang"] = code
    return RedirectResponse(request.headers.get("referer") or "/", status_code=303)


@app.get("/register")
def register_form(request: Request):
    return page(request, "register.html")


@app.post("/register")
def register(request: Request, db: Session = Depends(get_db),
             name: str = Form(...), mobile: str = Form(...), email: str = Form(...),
             password: str = Form(...), village: str = Form(""), district: str = Form(""),
             language: str = Form("English")):
    email = email.strip().lower()
    if len(password) < 6:
        return page(request, "register.html", status_code=400, error=T(request, "Password must have at least 6 characters."))
    if not mobile.strip().isdigit() or len(mobile.strip()) != 10:
        return page(request, "register.html", status_code=400, error=T(request, "Enter a 10-digit mobile number."))
    if db.query(User).filter_by(email=email).first():
        return page(request, "register.html", status_code=400, error=T(request, "This email is already registered."))
    user = User(name=name.strip(), mobile=mobile.strip(), email=email, password_hash=hash_password(password),
                village=village.strip(), district=district.strip(), language=language)
    db.add(user)
    db.commit()
    request.session["uid"] = user.id
    request.session["lang"] = "ta" if language == "Tamil" else "en"
    return RedirectResponse("/dashboard", status_code=303)


@app.get("/login")
def login_form(request: Request):
    return page(request, "login.html")


@app.post("/login")
def login(request: Request, db: Session = Depends(get_db),
          email: str = Form(...), password: str = Form(...)):
    user = db.query(User).filter_by(email=email.strip().lower()).first()
    if not user or not check_password(password, user.password_hash):
        return page(request, "login.html", status_code=400, error=T(request, "Wrong email or password."))
    request.session["uid"] = user.id
    request.session["lang"] = "ta" if user.language == "Tamil" else "en"
    return RedirectResponse("/dashboard", status_code=303)


@app.get("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/", status_code=303)


# ---------- farmer pages (login needed) ----------
@app.get("/dashboard")
def dashboard(request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)
    recent = db.query(Detection).filter_by(user_id=user.id).order_by(Detection.id.desc()).limit(3).all()
    total = db.query(Detection).filter_by(user_id=user.id).count()
    return page(request, "dashboard.html", user, recent=recent, total=total)


@app.get("/detect")
def detect_form(request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)
    return page(request, "detect.html", user, crops=CROPS, model_ready=ai.model_ready())


@app.post("/detect")
async def detect(request: Request, db: Session = Depends(get_db),
                 crop: str = Form(...), photo: UploadFile = File(...)):
    user = current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)

    def fail(message):
        return page(request, "detect.html", user, status_code=400, crops=CROPS,
                    model_ready=ai.model_ready(), error=message)

    if crop not in CROPS:
        return fail(T(request, "Please select a crop from the list."))
    data = await photo.read()
    if len(data) > 8 * 1024 * 1024:
        return fail(T(request, "The image is larger than 8 MB."))
    img, problem = ai.check_image(data)
    if problem:
        return fail(T(request, problem))
    try:
        label, confidence = ai.predict(img)
    except ai.ModelMissing:
        return fail(T(request, "The AI model is not added yet. Train it first (see README, step 'AI model')."))
    except Exception as e:                      # model could not load or run
        traceback.print_exc()                   # full details appear in the terminal
        return fail(f"The AI model could not run: {type(e).__name__}: {e}")

    d = knowledge.info(label, lang_of(request))
    status = "healthy" if d.get("healthy") else "detected"
    if confidence < ai.MIN_CONFIDENCE:
        status = "inconclusive"
    filename = f"{uuid.uuid4().hex}.jpg"
    img.save(UPLOADS / filename, "JPEG", quality=90)
    rec = Detection(user_id=user.id, crop=crop, label=label, confidence=round(confidence, 1),
                    status=status, image_file=filename)
    db.add(rec)
    db.commit()
    return page(request, "result.html", user, rec=rec, d=d)


@app.get("/history")
def history(request: Request, db: Session = Depends(get_db)):
    user = current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)
    rows = db.query(Detection).filter_by(user_id=user.id).order_by(Detection.id.desc()).all()
    return page(request, "history.html", user, rows=rows)


@app.get("/weather")
def weather_page(request: Request, db: Session = Depends(get_db), place: str = ""):
    user = current_user(request, db)
    if not user:
        return RedirectResponse("/login", status_code=303)
    place = place.strip() or user.district
    ctx = {"place": place, "w": None, "alerts": [], "tips": [], "message": None}
    if not place:
        ctx["message"] = T(request, "Type your district or town to see the weather.")
    else:
        try:
            w = weather.get_weather(place)
            if w is None:
                ctx["message"] = T(request, "Could not find '{place}'. Try the district name in English.").format(place=place)
            else:
                ctx["w"] = w
                ctx["alerts"], ctx["tips"] = weather.advice(w)
        except Exception:
            ctx["message"] = T(request, "Weather service is not reachable now. Check your internet and try again.")
    return page(request, "weather.html", user, **ctx)
