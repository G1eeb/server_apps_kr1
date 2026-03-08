from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List, Dict, Any
from fastapi.responses import FileResponse

import models

test_app = FastAPI()

# Task 1.2
@test_app.get("/")
def root():
    return FileResponse("index.html")

# Task 1.3
class Numbers(BaseModel):
    num1: float
    num2: float

@test_app.post("/calculate")
def calculate(numbers: Numbers):
    return {"sum": numbers.num1 + numbers.num2}

# Task 1.4
profile = models.User(
    name = "Круцяк Глеб",
    id = 1
)

@test_app.get("/profile")
def get_profile():
    return {"user": profile}

# Task 1.5
def check_adult(age: int) -> bool:
    return age >= 18

@test_app.post("/user")
def check_age(user: models.UserAge):
    is_adult = check_adult(user.age)
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }
    
# Task 2.1
feedbacks_db: List[Dict[str, Any]] = []

@test_app.post("/feedback", response_model=Dict[str, str])
def create_feedback(feedback: models.Feedback):
    feedbacks_db.append(feedback.model_dump())
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранен."}