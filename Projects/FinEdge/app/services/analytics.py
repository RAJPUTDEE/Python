from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from collections import defaultdict
from app.models.transaction import Transaction, TransactionType

async def get_summary(user_id: int, db: AsyncSession) -> dict:
    result = await db.execute(
        select(Transaction.type, func.sum(Transaction.amount))
        .where(Transaction.user_id == user_id)
        .group_by(Transaction.type)
    )
    totals = {row[0]: row[1] for row in result.all()}
    income = totals.get(TransactionType.income, 0.0)
    expenses = totals.get(TransactionType.expense, 0.0)
    return {"total_income": income, "total_expenses": expenses, "balance": income - expenses}

async def get_monthly_trends(user_id: int, db: AsyncSession) -> list[dict]:
    result = await db.execute(
        select(Transaction.date, Transaction.type, Transaction.amount)
        .where(Transaction.user_id == user_id)
    )
    monthly: dict = defaultdict(lambda: {"income": 0.0, "expenses": 0.0})
    for row in result.all():
        month_key = row.date.strftime("%Y-%m")
        if row.type == TransactionType.income:
            monthly[month_key]["income"] += row.amount
        else:
            monthly[month_key]["expenses"] += row.amount

    return [
        {"month": m, **v, "balance": v["income"] - v["expenses"]}
        for m, v in sorted(monthly.items())
    ]
