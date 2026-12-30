from datetime import datetime, timezone
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# SQLite file for development. For PostgreSQL later, only this URL changes.
engine = create_engine("sqlite:///app.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()


def now():
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    mobile = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    village = Column(String, default="")
    district = Column(String, default="")
    language = Column(String, default="English")
    created_at = Column(DateTime, default=now)


class Detection(Base):
    __tablename__ = "detections"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    crop = Column(String, nullable=False)
    label = Column(String, default="")        # model class name
    confidence = Column(Float, default=0.0)   # 0 - 100
    status = Column(String, default="")       # detected / healthy / inconclusive
    image_file = Column(String, default="")
    created_at = Column(DateTime, default=now)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
