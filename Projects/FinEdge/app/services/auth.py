from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import bcrypt
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
from app.models.user import User
from app.schemas.user import UserCreate
from app.utils.jwt import create_access_token, decode_token
from app.exceptions.exceptions import ConflictException, UnauthorizedException
from app.database import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())

async def register_user(data: UserCreate, db: AsyncSession) -> User:
    existing = await db.scalar(select(User).where(User.email == data.email))
    if existing:
        raise ConflictException("Email already registered")
    user = User(name=data.name, email=data.email, hashed_password=hash_password(data.password))
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def login_user(email: str, password: str, db: AsyncSession) -> str:
    user = await db.scalar(select(User).where(User.email == email))
    if not user or not verify_password(password, user.hashed_password):
        raise UnauthorizedException("Invalid credentials")
    return create_access_token({"sub": str(user.id)})

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)) -> User:
    payload = decode_token(token)
    user = await db.get(User, int(payload["sub"]))
    if not user:
        raise UnauthorizedException("User not found")
    return user
