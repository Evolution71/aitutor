from fastapi import APIRouter, UploadFile, File, Request
from fastapi.templating import Jinja2Templates
from engine import AITutorEngine

# This 'prefix' ensures your routes don't crash into Gagan's existing routes
router = APIRouter(prefix="/ai-tutor")
templates = Jinja2Templates(directory="templates/ai_tutor")
engine = AITutorEngine()

@router.get("/")
async def show_ui(request: Request, theme: str = "bento"):
    # The 'theme' variable handles the 10 different looks
    return templates.TemplateResponse("index.html", {"request": request, "theme": theme})

@router.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    audio_data = await file.read()
    return engine.analyze_audio(audio_data, file.content_type)