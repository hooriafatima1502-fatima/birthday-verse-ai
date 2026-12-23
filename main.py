import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class VerseRequest(BaseModel):
    name: str
    relation: str = "friend"
    tone: str = "warm"

@app.post("/api/generate-verse")
def generate_verse(req: VerseRequest):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY missing")

    client = genai.Client(api_key=api_key)
    prompt = (
        f"Write a short, heartfelt {req.tone} birthday verse for {req.name}, "
        f"who is my {req.relation}. Keep it 4 to 6 lines."
    )
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return {"verse": response.text}
