import pandas as pd, os
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.config import settings

upload_router = APIRouter()

@upload_router.post("/upload")
async def upload(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(400, "CSV only")
    df = pd.read_csv(file.file)          # dummy CSV accepted
    df.to_csv(settings.DATA_PATH, index=False)
    return {"rows": len(df)}
