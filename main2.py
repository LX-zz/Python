from fastapi import FastAPI, HTTPException
from models import User, UserWithId, Feedback

main2 = FastAPI(
    title="Моё FastAPI приложение",
    description="API с информацией о пользователе, проверкой возраста и обратной связью",
    version="3.0.0"
)
feedback_storage = []

user_with_id = UserWithId(name="Ваше Имя и Фамилия", id=1)

@main2.post("/feedback", response_model=dict)
async def create_feedback(feedback: Feedback):
    feedback_storage.append(feedback)

    return {
        "message": f"Feedback received. Thank you, {feedback.name}."
    }

@main2.get("/feedback/all", response_model=list)
async def get_all_feedback():

    return feedback_storage

@main2.get("/users")
async def get_user():
    return user_with_id

@main2.post("/user", response_model=dict)
async def check_user_age(user: User):
    if user.age < 0:
        raise HTTPException(status_code=400, detail="Возраст не может быть отрицательным")
    
    if user.age > 150:
        raise HTTPException(status_code=400, detail="Слишком большой возраст")
    
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

from pydantic import BaseModel as BaseModelCalc

class Numbers(BaseModelCalc):
    num1: float
    num2: float

@main2.post("/calculate")
async def calculate(numbers: Numbers):

    result = numbers.num1 + numbers.num2
    return {"result": result}

@main2.get("/")
async def root():
    return {
        "message": "Добро пожаловать в API!",
        "endpoints": {
            "GET /": "Эта информация",
            "GET /users": "Тестовые данные пользователя (с id)",
            "POST /user": "Проверка возраста пользователя (с age)",
            "POST /calculate": "Калькулятор суммы двух чисел",
            "POST /feedback": "Отправить отзыв",
            "GET /feedback/all": "Посмотреть все отзывы"
        }
    }