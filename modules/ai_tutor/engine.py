import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

class AITutorEngine:
    def __init__(self):
        # Gemini 3 Flash for maximum speed and performance
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    def analyze_audio(self, audio_bytes, mime_type):
        prompt = """
        Act as an AI Tutor. Analyze this audio for:
        1. Knowledge Gaps: What concepts did the user miss?
        2. Quiz: Create a 5-question MC quiz based on these gaps.
        3. Explanations: Provide a detailed explanation for each answer.
        Return ONLY a JSON object:
        {
          "gaps": ["gap1", "gap2"],
          "quiz": [{"q": "...", "options": [], "a": "...", "explanation": "..."}]
        }
        """
        
        response = self.client.models.generate_content(
            model="gemini-3-flash",
            contents=[
                types.Part.from_bytes(data=audio_bytes, mime_type=mime_type),
                prompt
            ],
            config=types.GenerateContentConfig(response_mime_type="application/json")
        )
        return json.loads(response.text)