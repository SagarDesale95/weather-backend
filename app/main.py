from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

# YOUR HARDCODED API KEY
API_KEY = "6d82f31b4637967a7f9dd46bad28476c"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

app = FastAPI()

# Allow all origins (for React frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Backend is running successfully with hardcoded API key"}

@app.get("/weather")
def get_weather(city: str):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(BASE_URL, params=params)

    # If API returns error
    if response.status_code != 200:
        return {"error": "City not found or invalid request"}

    return response.json()

