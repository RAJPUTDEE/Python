from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime, func
from app.database import Base

class Budget(Base):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    month = Column(String, nullable=False)  # Format: "YYYY-MM"
    monthly_goal = Column(Float, nullable=False)
    savings_target = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
