from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user import UserCreate, UserResponse, LoginRequest, TokenResponse
from app.services.auth import register_user, login_user
from app.database import get_db

async def register(data: UserCreate, db: AsyncSession = Depends(get_db)) -> UserResponse:
    user = await register_user(data, db)
    return user

async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)) -> TokenResponse:
    token = await login_user(data.email, data.password, db)
    return TokenResponse(access_token=token)
