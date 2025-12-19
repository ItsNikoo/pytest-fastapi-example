from datetime import datetime
from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, field_validator

app = FastAPI()

cars = {}
current_id = 1


class Car(BaseModel):
    brand: str
    model: str
    year: int
    mileage: int

    @field_validator("year")
    def year_validator(cls, v):
        current_year = datetime.now().year
        if v < 1886:
            raise ValueError("Год не может быть меньше 1886")
        elif v > current_year + 1:
            raise ValueError(f"Год не может быть больше {current_year + 1}")
        return v

    @field_validator("mileage")
    def mileage_validator(cls, v):
        if v < 0:
            raise ValueError("Пробег не может быть отрицательным")
        return v


@app.get("/")
def read_root():
    return {"message": "Hello World"}


# CREATE
@app.post("/cars", response_model=Car)
def create_car(car: Car):
    global current_id
    car_id = current_id
    cars[car_id] = {
        "id": car_id,
        "brand": car.brand,
        "model": car.model,
        "year": car.year,
        "mileage": car.mileage
    }
    current_id += 1
    return {**cars[car_id]}


# READ ALL
@app.get("/cars", response_model=List[dict])
def read_cars(skip: int = 0, limit: int = 10):
    return list(cars.values())[skip:skip + limit]


@app.get("/cars/{car_id}")
def read_car(car_id: int):
    if car_id not in cars:
        raise HTTPException(status_code=404, detail="Машина не найдена")
    return cars[car_id]
