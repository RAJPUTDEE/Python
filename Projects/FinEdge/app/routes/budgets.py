from fastapi import APIRouter
from app.controllers import budgets as ctrl
from app.schemas.budget import BudgetResponse, BudgetCreate

router = APIRouter(prefix="/budgets", tags=["Budgets"])

router.post("", response_model=BudgetResponse, status_code=201)(ctrl.create)
router.get("", response_model=list[BudgetResponse])(ctrl.get_all)
router.get("/{budget_id}", response_model=BudgetResponse)(ctrl.get_one)
