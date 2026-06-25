from pydantic import BaseModel, field_validator
from datetime import datetime
import re

class BudgetCreate(BaseModel):
    month: str  # "YYYY-MM"
    monthly_goal: float
    savings_target: float

    @field_validator("month")
    @classmethod
    def validate_month_format(cls, v):
        if not re.match(r"^\d{4}-\d{2}$", v):
            raise ValueError("Month must be in YYYY-MM format")
        return v

class BudgetResponse(BaseModel):
    id: int
    user_id: int
    month: str
    monthly_goal: float
    savings_target: float
    created_at: datetime

    model_config = {"from_attributes": True}
