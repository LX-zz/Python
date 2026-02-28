from fastapi import FastAPI

first = FastAPI()


@first.get("/")
async def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}
