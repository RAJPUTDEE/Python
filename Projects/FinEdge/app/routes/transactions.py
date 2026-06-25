from fastapi import APIRouter
from app.controllers import transactions as ctrl
from app.schemas.transaction import TransactionResponse

router = APIRouter(prefix="/transactions", tags=["Transactions"])

router.post("", response_model=TransactionResponse, status_code=201)(ctrl.create)
router.get("", response_model=list[TransactionResponse])(ctrl.get_all)
router.get("/{tx_id}", response_model=TransactionResponse)(ctrl.get_one)
router.patch("/{tx_id}", response_model=TransactionResponse)(ctrl.update)
router.delete("/{tx_id}", status_code=200)(ctrl.delete)
