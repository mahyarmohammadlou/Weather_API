import os
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

app = FastAPI()

# Read API key from environment variables
API_KEY = os.getenv("OPENWEATHERMAP_API_KEY")


class WeatherResponse(BaseModel):
    city: str
    temperature: float
    description: str


@app.get("/weather/{city}", response_model=WeatherResponse)
def get_weather(city: str):
    if not API_KEY:
        raise HTTPException(status_code=500, detail="API key is not configured on the server.")

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 404:
            raise HTTPException(status_code=404, detail=f"City '{city}' not found.")
        elif response.status_code == 401:
            raise HTTPException(status_code=500, detail="Authentication with weather service failed.")

        response.raise_for_status()
        data = response.json()

        return WeatherResponse(
            city=data["name"],
            temperature=data["main"]["temp"],
            description=data["weather"][0]["description"]
        )

    except requests.exceptions.Timeout:
        raise HTTPException(status_code=504, detail="Weather service request timed out.")
    except requests.exceptions.RequestException:
        raise HTTPException(status_code=500, detail="Failed to connect to the weather service.")
