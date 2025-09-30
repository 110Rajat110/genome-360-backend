from fastapi import APIRouter
from .upload import upload_router
from .predict import predict_router

router = APIRouter()
router.include_router(upload_router, tags=["upload"])
router.include_router(predict_router, tags=["predict"])
