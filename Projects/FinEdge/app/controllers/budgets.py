from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.schemas.budget import BudgetCreate, BudgetResponse
from app.models.budget import Budget
from app.services.auth import get_current_user
from app.models.user import User
from app.database import get_db
from app.exceptions.exceptions import NotFoundException

async def create(
    data: BudgetCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> BudgetResponse:
    budget = Budget(user_id=current_user.id, **data.model_dump())
    db.add(budget)
    await db.commit()
    await db.refresh(budget)
    return budget

async def get_all(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[BudgetResponse]:
    result = await db.execute(select(Budget).where(Budget.user_id == current_user.id))
    return result.scalars().all()

async def get_one(
    budget_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> BudgetResponse:
    budget = await db.scalar(select(Budget).where(Budget.id == budget_id, Budget.user_id == current_user.id))
    if not budget:
        raise NotFoundException("Budget not found")
    return budget
