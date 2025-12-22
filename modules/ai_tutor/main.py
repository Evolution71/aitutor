import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .router import router as ai_tutor_router

app = FastAPI()

# Absolute path to the statics folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATICS_DIR = os.path.abspath(os.path.join(BASE_DIR, "../../statics"))

# This links http://127.0.0.1:8000/static to your /statics folder
app.mount("/static", StaticFiles(directory=STATICS_DIR), name="static")

app.include_router(ai_tutor_router)