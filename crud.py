from sqlalchemy.orm import Session
from models import User, Prediction
from schemas import UserCreate, PredictionInput
from auth import hash_password, verify_password

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, user: UserCreate):
    hashed_pw = hash_password(user.password)
    db_user = User(name=user.name, email=user.email, password=hashed_pw)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if user and verify_password(password, user.password):
        return user
    return None

def save_prediction(db: Session, user_id: int, features: PredictionInput, result: bool):
    pred = Prediction(
        user_id=user_id,
        age=features.age,
        high_blood_pressure=features.high_blood_pressure,
        cold_hands_feet=features.cold_hands_feet,
        snoring_sleep_apnea=features.snoring_sleep_apnea,
        chest_pain=features.chest_pain,
        prediction_result=result
    )
    db.add(pred)
    db.commit()
    db.refresh(pred)
    return pred

def get_user_predictions(db: Session, user_id: int):
    return db.query(Prediction).filter(Prediction.user_id == user_id).all()
