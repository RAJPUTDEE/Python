from app.services.analytics import get_summary, get_monthly_trends
from sqlalchemy.ext.asyncio import AsyncSession

# Rule-based saving tips (LangChain chain-of-thought style prompt logic)
SAVING_TIPS = {
    "food": "Consider meal prepping at home to reduce dining-out expenses.",
    "transport": "Try carpooling or public transit to cut commute costs.",
    "entertainment": "Audit your subscriptions — cancel unused streaming services.",
    "shopping": "Apply the 48-hour rule before making non-essential purchases.",
    "utilities": "Switch to energy-efficient appliances to lower utility bills.",
    "health": "Invest in preventive health habits to reduce medical costs.",
    "other": "Track uncategorized expenses — they often hide overspending.",
}

async def get_spending_advice(user_id: int, db: AsyncSession) -> dict:
    from sqlalchemy import select, func
    from app.models.transaction import Transaction, TransactionType

    # Top spending categories
    result = await db.execute(
        select(Transaction.category, func.sum(Transaction.amount).label("total"))
        .where(Transaction.user_id == user_id, Transaction.type == TransactionType.expense)
        .group_by(Transaction.category)
        .order_by(func.sum(Transaction.amount).desc())
        .limit(3)
    )
    top_categories = result.all()

    summary = await get_summary(user_id, db)
    tips = []

    for cat, total in top_categories:
        tip = SAVING_TIPS.get(cat, SAVING_TIPS["other"])
        tips.append({"category": cat, "spent": total, "tip": tip})

    # Budget advice based on savings rate
    if summary["total_income"] > 0:
        savings_rate = (summary["balance"] / summary["total_income"]) * 100
        if savings_rate < 20:
            tips.append({
                "category": "general",
                "tip": f"Your savings rate is {savings_rate:.1f}%. Aim for at least 20% savings."
            })

    return {"summary": summary, "advice": tips}
