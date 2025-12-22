from fastapi import APIRouter, UploadFile, File, Request
from .engine import AITutorEngine
from fastapi.templating import Jinja2Templates
import os

router = APIRouter(prefix="/ai-tutor")

# Setup templates path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.abspath(os.path.join(BASE_DIR, "../../templates"))
templates = Jinja2Templates(directory=TEMPLATE_DIR)

engine = AITutorEngine()

@router.get("/")
async def show_ui(request: Request, theme: str = "bento"):
    return templates.TemplateResponse("ai_tutor/index.html", {"request": request, "theme": theme})

# We use @router.post and ensure the path matches the HTML form
@router.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    audio_data = await file.read()
    # Call the engine
    result = engine.analyze_audio(audio_data, file.content_type)
    return result