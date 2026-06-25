from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
from datetime import date
from app.schemas.transaction import TransactionCreate, TransactionUpdate, TransactionResponse
from app.services import transactions as tx_service
from app.services.auth import get_current_user
from app.models.user import User
from app.database import get_db

async def create(
    data: TransactionCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TransactionResponse:
    return await tx_service.create_transaction(current_user.id, data, db)

async def get_all(
    category: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[TransactionResponse]:
    return await tx_service.get_transactions(current_user.id, db, category, start_date, end_date)

async def get_one(
    tx_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TransactionResponse:
    return await tx_service.get_transaction_by_id(tx_id, current_user.id, db)

async def update(
    tx_id: int,
    data: TransactionUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> TransactionResponse:
    return await tx_service.update_transaction(tx_id, current_user.id, data, db)

async def delete(
    tx_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    await tx_service.delete_transaction(tx_id, current_user.id, db)
    return {"message": "Transaction deleted"}
