from fastapi import APIRouter
from app.controllers import auth as ctrl
from app.schemas.user import UserCreate, UserResponse, LoginRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["Auth"])

router.post("/register", response_model=UserResponse, status_code=201)(ctrl.register)
router.post("/login", response_model=TokenResponse)(ctrl.login)
