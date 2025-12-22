import json
import google.generativeai as genai

class AITutorEngine:
    def __init__(self):
        # REPLACE WITH YOUR AI STUDIO KEY
        self.api_key = "AIzaSy..." 
        genai.configure(api_key=self.api_key)
        print("--- Engine Initialized with Google Generative AI ---")

    def analyze_audio(self, audio_bytes, mime_type):
        try:
            # We use 'gemini-1.5-flash' which is the standard production model
            model = genai.GenerativeModel("gemini-1.5-flash")
            
            audio_part = {
                "mime_type": mime_type,
                "data": audio_bytes
            }
            
            prompt = """
            Analyze this audio lecture and return a JSON object with:
            1. "knowledge_gaps": list of strings.
            2. "quiz": list of 5 questions with "question", "options", and "correct_answer".
            """

            # NO RequestOptions here to avoid the version error
            response = model.generate_content([prompt, audio_part])
            
            # Helper to extract JSON if Gemini wraps it in markdown code blocks
            text = response.text.strip()
            if "```json" in text:
                text = text.split("```json")[1].split("```")[0].strip()
            elif "```" in text:
                text = text.split("```")[1].strip()
                
            return json.loads(text)
            
        except Exception as e:
            print(f"CRITICAL API ERROR: {str(e)}")
            return {"error": "API Error", "details": str(e)}