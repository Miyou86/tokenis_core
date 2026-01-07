from pydantic import BaseModel, EmailStr
from datetime import datetime


class ClientCreate(BaseModel):
    name: str
    email: EmailStr
    is_active: bool = True


class ClientResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True
