from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional
from datetime import date
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate, TransactionUpdate
from app.exceptions.exceptions import NotFoundException

# Keyword-based auto-categorization
CATEGORY_KEYWORDS = {
    "food": ["restaurant", "cafe", "pizza", "burger", "lunch", "dinner", "breakfast", "grocery"],
    "transport": ["uber", "lyft", "taxi", "bus", "metro", "fuel", "gas", "parking"],
    "utilities": ["electricity", "water", "internet", "phone", "bill"],
    "entertainment": ["netflix", "spotify", "cinema", "movie", "game"],
    "health": ["pharmacy", "doctor", "hospital", "medicine", "gym"],
    "shopping": ["amazon", "mall", "clothes", "shoes", "store"],
}

def auto_categorize(description: str) -> Optional[str]:
    if not description:
        return None
    desc_lower = description.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(kw in desc_lower for kw in keywords):
            return category
    return None

async def create_transaction(user_id: int, data: TransactionCreate, db: AsyncSession) -> Transaction:
    category = data.category
    if category == "auto" and data.description:
        category = auto_categorize(data.description) or "other"
    tx = Transaction(user_id=user_id, **data.model_dump(exclude={"category"}), category=category)
    db.add(tx)
    await db.commit()
    await db.refresh(tx)
    return tx

async def get_transactions(
    user_id: int, db: AsyncSession,
    category: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
) -> list[Transaction]:
    query = select(Transaction).where(Transaction.user_id == user_id)
    if category:
        query = query.where(Transaction.category == category)
    if start_date:
        query = query.where(Transaction.date >= start_date)
    if end_date:
        query = query.where(Transaction.date <= end_date)
    result = await db.execute(query.order_by(Transaction.date.desc()))
    return result.scalars().all()

async def get_transaction_by_id(tx_id: int, user_id: int, db: AsyncSession) -> Transaction:
    tx = await db.scalar(select(Transaction).where(Transaction.id == tx_id, Transaction.user_id == user_id))
    if not tx:
        raise NotFoundException("Transaction not found")
    return tx

async def update_transaction(tx_id: int, user_id: int, data: TransactionUpdate, db: AsyncSession) -> Transaction:
    tx = await get_transaction_by_id(tx_id, user_id, db)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(tx, field, value)
    await db.commit()
    await db.refresh(tx)
    return tx

async def delete_transaction(tx_id: int, user_id: int, db: AsyncSession):
    tx = await get_transaction_by_id(tx_id, user_id, db)
    await db.delete(tx)
    await db.commit()
