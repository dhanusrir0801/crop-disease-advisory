# CropCare AI - Version 1 (FastAPI)

Farmer registration/login, dashboard, leaf image upload, AI disease detection, disease guidance, history.

## Run on your PC
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload
Open http://127.0.0.1:8000  (API docs: http://127.0.0.1:8000/docs)

## AI model (needed for detection)
1. Download the PlantVillage tomato images (Kaggle) and keep only the tomato class folders.
2. Run `ml/train_tomato_model.py` in Google Colab (TensorFlow is already installed there).
3. Copy `tomato_model.keras` and `labels.json` into the `models/` folder.
4. On your PC: `pip install tensorflow` (if it fails on Python 3.14, create the venv with Python 3.12).

Until the model is added, everything works except the final prediction step.
"# crop-disease-advisory" 
