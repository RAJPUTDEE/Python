from fastapi import APIRouter
from app.controllers import analytics as ctrl

router = APIRouter(prefix="/analytics", tags=["Analytics"])

router.get("/summary")(ctrl.summary)
router.get("/trends")(ctrl.monthly_trends)
router.get("/advice")(ctrl.ai_advice)
