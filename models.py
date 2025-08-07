from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import date
import uuid


app = FastAPI()

class CARCreate (BaseModel):
    make: str
    model: str
    year: int
    price: float
    fuel_type: str
    gearbox: str
    number_of_doors: int


class USERSCreate(BaseModel):
    name: str
    email: EmailStr
    date_birth: date

## allows compatibility with ORM-style fields (optional here)
class CONFIG:
    orm_mode = True

# This will hide users_id from user. To be used only internally 
class USERS(USERSCreate):
    users_id: str = Field(default_factory=lambda: str(uuid.uuid4()))

# This will hide car_id from user. To be used only internally 
class CAR(CARCreate):
    car_id: str = Field(default_factory=lambda: str(uuid.uuid4()))