from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Scale frequencies (Sa values)
SCALES = {
    "C": 240,
    "C#": 254,
    "D": 270,
    "D#": 285,
    "E": 300,
    "F": 320,
    "G": 360,
}

# Tabla Taals
TAALS = {
    "Teentaal": 16,
    "Ektaal": 12,
    "Jhaptal": 10,
    "Rupak": 7
}

@app.get("/")
def home():
    return {"message": "Indian Classical Music API Running"}

@app.get("/scales")
def get_scales():
    return SCALES

@app.get("/taals")
def get_taals():
    return TAALS
