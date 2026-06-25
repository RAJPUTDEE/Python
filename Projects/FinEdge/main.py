from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import init_db
from app.middleware.middleware import LoggingMiddleware, GlobalExceptionMiddleware
from app.routes import auth, transactions, budgets, analytics

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(title="FinEdge – Personal Finance Tracker", version="1.0.0", lifespan=lifespan)

app.add_middleware(GlobalExceptionMiddleware)
app.add_middleware(LoggingMiddleware)

app.include_router(auth.router)
app.include_router(transactions.router)
app.include_router(budgets.router)
app.include_router(analytics.router)

@app.get("/health", tags=["Health"])
async def health():
    return {"status": "ok", "service": "FinEdge"}
