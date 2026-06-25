from pydantic import BaseModel, field_validator
from datetime import date, datetime
from typing import Optional
from app.models.transaction import TransactionType

class TransactionCreate(BaseModel):
    type: TransactionType
    category: str
    amount: float
    description: Optional[str] = None
    date: date

    @field_validator("amount")
    @classmethod
    def amount_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("Amount must be positive")
        return v

class TransactionUpdate(BaseModel):
    type: Optional[TransactionType] = None
    category: Optional[str] = None
    amount: Optional[float] = None
    description: Optional[str] = None
    date: Optional[date] = None

class TransactionResponse(BaseModel):
    id: int
    user_id: int
    type: TransactionType
    category: str
    amount: float
    description: Optional[str]
    date: date
    created_at: datetime

    model_config = {"from_attributes": True}
