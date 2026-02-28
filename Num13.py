from fastapi import FastAPI
from pydantic import BaseModel

Num13 = FastAPI()


class Numbers(BaseModel):
    num1: float
    num2: float


@Num13.post("/calculate")
async def calculate(numbers: Numbers):

    result = numbers.num1 + numbers.num2
    return {"result": result}
