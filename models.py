from pydantic import BaseModel, Field, field_validator
import re

class User(BaseModel):
    name: str
    id: int
    
class UserAge(BaseModel):
    name: str
    age: int
    
class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=150, description="имя от 2 до 50 символов")
    message: str = Field(min_length=10, max_length=500, description="отзыв от 10 до 500 символов")
    
    @field_validator('message')
    @classmethod
    def check_words(cls, v: str) -> str:
        words = ["кринж", "рофл", "вайб"]
        message_lower = v.lower()
        for word in words:
            if re.search(rf"\b{word}\b, message_lower"):
                raise ValueError(f'Использование недопустимых слов.')
        return v