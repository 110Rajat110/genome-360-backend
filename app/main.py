from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.router import router

app = FastAPI(title="Genome360-Prototype", version="0.1")

allowed = [
    "http://localhost:3000",
    "https://your-project.vercel.app"  # replace with your actual Vercel URL after deploy
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")
