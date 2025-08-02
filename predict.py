
# predict.py
import joblib
import numpy as np
from pydantic import BaseModel
from sqlalchemy.orm import Session
from models import Prediction
from datetime import datetime
from joblib import load
from datetime import timezone

# Define input structure
class PredictInput(BaseModel):
    user_id: int
    age: int
    high_blood_pressure: int
    cold_hands_feet: int
    snoring_sleep_apnea: int
    chest_pain: int
    

# Load model once
model = load('/Users/mac/Downloads/Project/voting_ensemble_model.joblib')

# Predict and save to DB
def make_prediction(input: PredictInput, db: Session):
    features = np.array([[  
        input.age,
        input.high_blood_pressure,
        input.cold_hands_feet,
        input.snoring_sleep_apnea,
        input.chest_pain
    ]])
    
    prediction = model.predict_proba(features)[0][1]  # Get probability of class 1
    stroke_risk = round(prediction * 100, 2)
    print("Stroke Risk:", stroke_risk)
    prediction_result = prediction > 0.2 
    at_risk = prediction_result

    db_prediction = Prediction(
        user_id=input.user_id,
        age=input.age,
        high_blood_pressure=input.high_blood_pressure,
        cold_hands_feet=input.cold_hands_feet,
        snoring_sleep_apnea=input.snoring_sleep_apnea,
        chest_pain=input.chest_pain,
        stroke_risk=stroke_risk,
        at_risk=at_risk,
        predicted_at=datetime.now(tz=timezone.utc),
        prediction_result=prediction,
    )
    

    db.add(db_prediction)
    db.commit()
    db.refresh(db_prediction)
    return db_prediction
