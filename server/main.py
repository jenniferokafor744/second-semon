from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random

app = FastAPI()

# Allow the HTML frontend to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Data ---
PALETTES = {
    "calm": ["#A8DADC", "#457B9D", "#1D3557", "#F1FAEE", "#E9C46A"],
    "energy": ["#F72585", "#7209B7", "#3A0CA3", "#4361EE", "#4CC9F0"],
    "nature": ["#606C38", "#283618", "#FEFAE0", "#DDA15E", "#BC6C25"],
    "dark": ["#0D0D0D", "#1A1A2E", "#16213E", "#0F3460", "#533483"],
    "warm": ["#FF6B6B", "#FF8E53", "#FFC55A", "#FFE66D", "#FFCBA4"],
}

class MoodRequest(BaseModel):
    mood: str

@app.get("/")
def root():
    return {"message": "Color Palette API is running!"}

@app.post("/palette")
def get_palette(request: MoodRequest):
    mood = request.mood.lower()

    matched_key = next(
        (key for key in PALETTES if key in mood),
        random.choice(list(PALETTES.keys()))
    )

    return {
        "mood": request.mood,
        "theme": matched_key,
        "colors": PALETTES[matched_key],
        "tip": f"This '{matched_key}' palette works great for {request.mood} vibes."
    }

@app.get("/moods")
def list_moods():
    return {"available_moods": list(PALETTES.keys())} 