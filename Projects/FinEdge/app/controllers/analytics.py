from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.analytics import get_summary, get_monthly_trends
from app.services.ai_advisor import get_spending_advice
from app.services.auth import get_current_user
from app.models.user import User
from app.database import get_db

async def summary(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict:
    return await get_summary(current_user.id, db)

async def monthly_trends(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list:
    return await get_monthly_trends(current_user.id, db)

async def ai_advice(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> dict:
    return await get_spending_advice(current_user.id, db)
