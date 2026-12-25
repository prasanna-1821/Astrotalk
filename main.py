
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import date

app = FastAPI(title="AstroTalk API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserDetails(BaseModel):
    name: str
    dob: date

def get_zodiac(day, month):
    signs = [
        ((3, 21), (4, 19), "Aries"),
        ((4, 20), (5, 20), "Taurus"),
        ((5, 21), (6, 20), "Gemini"),
        ((6, 21), (7, 22), "Cancer"),
        ((7, 23), (8, 22), "Leo"),
        ((8, 23), (9, 22), "Virgo"),
        ((9, 23), (10, 22), "Libra"),
        ((10, 23), (11, 21), "Scorpio"),
        ((11, 22), (12, 21), "Sagittarius"),
        ((12, 22), (1, 19), "Capricorn"),
        ((1, 20), (2, 18), "Aquarius"),
        ((2, 19), (3, 20), "Pisces")
    ]

    for start, end, sign in signs:
        if start[0] == end[0]:
            if start[0] == month and start[1] <= day <= end[1]:
                return sign
        else:
            if (month == start[0] and day >= start[1]) or \
               (month == end[0] and day <= end[1]):
                return sign

    return "Unknown"


@app.get("/")
def home():
    return {"message": "Welcome to AstroTalk API"}


@app.post("/predict")
def predict(user: UserDetails):

    zodiac = get_zodiac(user.dob.day, user.dob.month)

    predictions = {
        "Aries": "Today is a good day to start something new.",
        "Taurus": "Focus on financial planning and personal growth.",
        "Gemini": "Communication will bring new opportunities.",
        "Cancer": "Spend time with family and loved ones.",
        "Leo": "Your confidence can help you achieve your goals.",
        "Virgo": "Focus on your work and organize your plans.",
        "Libra": "Maintain balance in your personal life.",
        "Scorpio": "Trust yourself and stay focused.",
        "Sagittarius": "Explore new opportunities and ideas.",
        "Capricorn": "Hard work may bring positive results.",
        "Aquarius": "Creative ideas can make your day better.",
        "Pisces": "Take time for relaxation and self-care."
    }

    return {
        "name": user.name,
        "date_of_birth": str(user.dob),
        "zodiac_sign": zodiac,
        "daily_horoscope": predictions.get(zodiac),
        "love": "Be patient and communicate openly.",
        "career": "Stay focused on your professional goals.",
        "health": "Maintain a healthy routine.",
        "lucky_number": 7,
        "lucky_colour": "Blue"
    }
