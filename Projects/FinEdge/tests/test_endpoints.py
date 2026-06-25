import pytest
import pytest_asyncio
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.database import Base, get_db
from main import app

TEST_DB_URL = "sqlite+aiosqlite:///./test.db"

engine = create_async_engine(TEST_DB_URL, connect_args={"check_same_thread": False})
TestSession = async_sessionmaker(engine, expire_on_commit=False)

async def override_get_db():
    async with TestSession() as session:
        yield session

app.dependency_overrides[get_db] = override_get_db

@pytest_asyncio.fixture(autouse=True)
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest_asyncio.fixture
async def client():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as c:
        yield c

@pytest_asyncio.fixture
async def auth_headers(client):
    await client.post("/auth/register", json={
        "name": "Test User", "email": "test@example.com", "password": "secret123"
    })
    resp = await client.post("/auth/login", json={"email": "test@example.com", "password": "secret123"})
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.mark.asyncio
async def test_health(client):
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"

@pytest.mark.asyncio
async def test_register(client):
    resp = await client.post("/auth/register", json={
        "name": "Alice", "email": "alice@example.com", "password": "pass123"
    })
    assert resp.status_code == 201
    assert resp.json()["email"] == "alice@example.com"

@pytest.mark.asyncio
async def test_register_duplicate(client):
    payload = {"name": "Bob", "email": "bob@example.com", "password": "pass"}
    await client.post("/auth/register", json=payload)
    resp = await client.post("/auth/register", json=payload)
    assert resp.status_code == 409

@pytest.mark.asyncio
async def test_login(client):
    await client.post("/auth/register", json={"name": "U", "email": "u@e.com", "password": "pw"})
    resp = await client.post("/auth/login", json={"email": "u@e.com", "password": "pw"})
    assert resp.status_code == 200
    assert "access_token" in resp.json()

@pytest.mark.asyncio
async def test_login_invalid(client):
    resp = await client.post("/auth/login", json={"email": "x@x.com", "password": "wrong"})
    assert resp.status_code == 401

@pytest.mark.asyncio
async def test_create_transaction(client, auth_headers):
    resp = await client.post("/transactions", headers=auth_headers, json={
        "type": "expense", "category": "food", "amount": 50.0, "date": "2024-01-15"
    })
    assert resp.status_code == 201
    assert resp.json()["category"] == "food"

@pytest.mark.asyncio
async def test_get_transactions(client, auth_headers):
    await client.post("/transactions", headers=auth_headers, json={
        "type": "income", "category": "salary", "amount": 3000.0, "date": "2024-01-01"
    })
    resp = await client.get("/transactions", headers=auth_headers)
    assert resp.status_code == 200
    assert len(resp.json()) >= 1

@pytest.mark.asyncio
async def test_get_transaction_by_id(client, auth_headers):
    create_resp = await client.post("/transactions", headers=auth_headers, json={
        "type": "expense", "category": "transport", "amount": 20.0, "date": "2024-01-10"
    })
    tx_id = create_resp.json()["id"]
    resp = await client.get(f"/transactions/{tx_id}", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["id"] == tx_id

@pytest.mark.asyncio
async def test_update_transaction(client, auth_headers):
    create_resp = await client.post("/transactions", headers=auth_headers, json={
        "type": "expense", "category": "food", "amount": 30.0, "date": "2024-01-05"
    })
    tx_id = create_resp.json()["id"]
    resp = await client.patch(f"/transactions/{tx_id}", headers=auth_headers, json={"amount": 45.0})
    assert resp.status_code == 200
    assert resp.json()["amount"] == 45.0

@pytest.mark.asyncio
async def test_delete_transaction(client, auth_headers):
    create_resp = await client.post("/transactions", headers=auth_headers, json={
        "type": "expense", "category": "other", "amount": 10.0, "date": "2024-01-20"
    })
    tx_id = create_resp.json()["id"]
    resp = await client.delete(f"/transactions/{tx_id}", headers=auth_headers)
    assert resp.status_code == 200
    not_found = await client.get(f"/transactions/{tx_id}", headers=auth_headers)
    assert not_found.status_code == 404

@pytest.mark.asyncio
async def test_summary(client, auth_headers):
    await client.post("/transactions", headers=auth_headers, json={
        "type": "income", "category": "salary", "amount": 2000.0, "date": "2024-01-01"
    })
    await client.post("/transactions", headers=auth_headers, json={
        "type": "expense", "category": "food", "amount": 500.0, "date": "2024-01-10"
    })
    resp = await client.get("/analytics/summary", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data["total_income"] == 2000.0
    assert data["total_expenses"] == 500.0
    assert data["balance"] == 1500.0
