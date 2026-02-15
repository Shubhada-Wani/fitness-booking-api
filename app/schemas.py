from pydantic import BaseModel, EmailStr, constr
from datetime import datetime

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: constr(max_length=72)  

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class FitnessClassCreate(BaseModel):
    name: str
    dateTime: datetime
    instructor: str
    availableSlots: int

class BookingCreate(BaseModel):
    class_id: int
    client_name: str
    client_email: EmailStr
