from pydantic import BaseModel, EmailStr
from typing import List
from datetime import datetime

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PredictionInput(BaseModel):
    age: int
    high_blood_pressure: bool
    cold_hands_feet: bool
    snoring_sleep_apnea: bool
    chest_pain: bool

class PredictionOut(PredictionInput):
    prediction_result: float
    predicted_at: datetime
    at_risk: bool

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        orm_mode = True
