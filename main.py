# main.py
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import models, schemas
from database import engine, get_db
from auth import register_user, login_user
from predict import make_prediction, PredictInput
from auth import router as auth_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Welcome to the Stroke Prediction API"}

# Register endpoint
@app.post("/register", response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return register_user(user, db)

# Login endpoint
@app.post("/login", response_model=schemas.UserOut)
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    return login_user(user, db)

# Predict endpoint (uses JSON body input)
@app.post("/predict", response_model=schemas.PredictionOut)
def predict(input: PredictInput, db: Session = Depends(get_db)):
    return make_prediction(input, db)

# Get prediction history by user
@app.get("/predictions", response_model=List[schemas.PredictionOut])
def get_predictions(user_id: int, db: Session = Depends(get_db)):
    predictions = db.query(models.Prediction).filter(models.Prediction.user_id == user_id).all()
    return predictions
