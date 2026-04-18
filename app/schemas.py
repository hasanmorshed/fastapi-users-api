from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserCreate(BaseModel):
    full_name: str
    username: str
    email: EmailStr
    phone: str
    age: int
    gender: str
    address: str


class UserOut(UserCreate):
    id: int
    is_active: bool
    role: str
    created_at: datetime

    class Config:
        from_attributes = True
