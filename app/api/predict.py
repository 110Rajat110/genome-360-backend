import joblib, pandas as pd, os
from fastapi import APIRouter, HTTPException, Query
from app.core.config import settings
from app.ml.inference import predict_sample

predict_router = APIRouter()

@predict_router.get("/predict")
def predict(
    f0: float | None = Query(default=None),
    f1: float | None = Query(default=None),
):
    if not os.path.exists(settings.MODEL_PATH):
        raise HTTPException(400, "Model not trained yet. Run training first.")
    model, feat = joblib.load(settings.MODEL_PATH)

    row = feat.copy()
    if f0 is not None: row["f0"] = f0
    if f1 is not None: row["f1"] = f1

    df = pd.DataFrame([row])
    pred, prob = predict_sample(model, df)
    return {"prediction": int(pred), "probability": float(prob)}
