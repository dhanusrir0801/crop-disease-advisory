import json
import re
from pathlib import Path

DATA = Path(__file__).parent / "data"
DISEASES = json.loads((DATA / "diseases.json").read_text(encoding="utf-8"))
DISEASES_TA = json.loads((DATA / "diseases_ta.json").read_text(encoding="utf-8"))


def _key(text):
    """'Tomato___Healthy' and 'Tomato___healthy' must match, so ignore case, spaces and symbols."""
    return re.sub(r"[^a-z0-9]", "", text.lower())


_EN = {_key(k): v for k, v in DISEASES.items()}
_TA = {_key(k): v for k, v in DISEASES_TA.items()}


def info(label, lang="en"):
    found = _EN.get(_key(label))
    if not found:
        return {"name": label.split("___")[-1].replace("_", " "), "symptoms": "-", "causes": "-",
                "prevention": [], "guidance": ["Ask your agriculture officer for advice."]}
    if lang == "ta" and _key(label) in _TA:
        return {**found, **_TA[_key(label)]}        # keeps flags such as "healthy"
    return found
