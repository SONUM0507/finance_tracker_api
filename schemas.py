from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    name: str
    role: str

class TransactionBase(BaseModel):
    amount: float
    type: str
    category: str
    date: date
    note: str

class TransactionUpdate(BaseModel):
    amount: float | None = None
    category: str | None = None
    note: str | None = None

class TransactionResponse(TransactionBase):
    id: int
    class Config:
        orm_mode = True
