from pydantic import BaseModel
from datetime import datetime


class AccountCreate(BaseModel):
    client_id: int
    name: str
    type: str
    currency: str
    is_active: bool = True


class AccountResponse(BaseModel):
    id: int
    client_id: int
    name: str
    type: str
    currency: str
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True
