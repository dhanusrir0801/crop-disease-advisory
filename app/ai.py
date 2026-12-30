"""Image checks + disease model. The trained model is loaded only when it exists."""
import io
import json
from pathlib import Path

import numpy as np
from PIL import Image, UnidentifiedImageError

MODEL_PATH = Path("models/tomato_model.keras")
LABELS_PATH = Path("models/labels.json")
MIN_CONFIDENCE = 70.0          # below this we show "inconclusive"
_model = None


class ModelMissing(Exception):
    pass


def check_image(data: bytes):
    """Return (PIL image, None) if usable, otherwise (None, reason)."""
    try:
        img = Image.open(io.BytesIO(data))
        img.verify()
        img = Image.open(io.BytesIO(data)).convert("RGB")
    except (UnidentifiedImageError, OSError):
        return None, "The file could not be read as an image. Please upload a JPG or PNG photo."
    if img.format not in ("JPEG", "PNG") and Image.open(io.BytesIO(data)).format not in ("JPEG", "PNG"):
        return None, "Only JPG and PNG images are supported."
    if min(img.size) < 100:
        return None, "The image is too small. Please upload a clearer, larger photo."

    gray = np.asarray(img.resize((256, 256)).convert("L"), dtype=float)
    lap = (-4 * gray[1:-1, 1:-1] + gray[:-2, 1:-1] + gray[2:, 1:-1]
           + gray[1:-1, :-2] + gray[1:-1, 2:])
    if lap.var() < 30:
        return None, "The photo looks blurry. Please take a sharper photo in good light."

    hsv = np.asarray(img.resize((128, 128)).convert("HSV"), dtype=float)
    green = (hsv[..., 0] > 30) & (hsv[..., 0] < 115) & (hsv[..., 1] > 40) & (hsv[..., 2] > 40)
    if green.mean() < 0.10:
        return None, "This does not look like a leaf photo. Please upload a close photo of a leaf."
    return img, None


def model_ready():
    return MODEL_PATH.exists() and LABELS_PATH.exists()


def predict(img):
    """Return (label, confidence 0-100). Raises ModelMissing if no trained model yet."""
    global _model
    if not model_ready():
        raise ModelMissing
    import tensorflow as tf                      # imported only when needed
    if _model is None:
        _model = tf.keras.models.load_model(MODEL_PATH)
    labels = json.loads(LABELS_PATH.read_text())
    x = np.asarray(img.resize((224, 224)), dtype="float32")[None, ...]
    probs = _model.predict(x, verbose=0)[0]
    i = int(np.argmax(probs))
    return labels[i], float(probs[i]) * 100
