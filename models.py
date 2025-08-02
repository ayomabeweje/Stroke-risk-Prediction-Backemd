from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    predictions = relationship("Prediction", back_populates="user")

class Prediction(Base):
    __tablename__ = "predictions"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    age = Column(Integer, nullable=False)
    high_blood_pressure = Column(Boolean, nullable=False)
    cold_hands_feet = Column(Boolean, nullable=False)
    snoring_sleep_apnea = Column(Boolean, nullable=False)
    chest_pain = Column(Boolean, nullable=False)
    stroke_risk = Column(Float, nullable=False)
    prediction_result = Column(Float, nullable=False)
    at_risk = Column(Boolean)
    predicted_at = Column(DateTime, default=datetime.utcnow, server_default=func.now())
    user = relationship("User", back_populates="predictions")
