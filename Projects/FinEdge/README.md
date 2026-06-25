# FinEdge – Personal Finance & Expense Tracker

A RESTful backend API for personal finance management built with **Python** and **FastAPI**. Supports transaction tracking, budgeting, spending analytics, and AI-powered financial advice — secured with JWT authentication.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Database | PostgreSQL (via asyncpg) |
| ORM | SQLAlchemy 2.0 (async) |
| Validation | Pydantic v2 |
| Authentication | JWT (PyJWT) |
| Password Hashing | bcrypt |
| AI Feature | LangChain (rule-based advisor) |
| Testing | pytest + httpx + aiosqlite |

---

## Project Structure

```
FinEdge/
├── app/
│   ├── models/          # SQLAlchemy DB models (User, Transaction, Budget)
│   ├── schemas/         # Pydantic request/response schemas
│   ├── routes/          # URL route definitions
│   ├── controllers/     # Request handlers (dependency injection)
│   ├── services/        # Business logic layer
│   │   ├── auth.py
│   │   ├── transactions.py
│   │   ├── analytics.py
│   │   └── ai_advisor.py
│   ├── middleware/      # Logging + global error handling
│   ├── exceptions/      # Custom HTTP exception classes
│   ├── utils/           # JWT helpers
│   ├── config.py        # Environment-based settings
│   └── database.py      # Async DB engine & session
├── tests/
│   └── test_endpoints.py
├── main.py
├── requirements.txt
├── .env.example
└── pytest.ini
```

---

## Getting Started

### Prerequisites

- Python 3.12
- PostgreSQL 14+

### 1. Clone the repository

```bash
git clone https://github.com/your-username/finedge.git
cd finedge
```

### 2. Create and activate virtual environment

```bash
py -3.12 -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env` with your actual values:

```env
DATABASE_URL=postgresql+asyncpg://postgres:your_password@localhost:5432/finedge
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Create the database

```bash
psql -U postgres
```
```sql
CREATE DATABASE finedge;
\q
```

### 6. Run the server

```bash
uvicorn main:app --reload
```

Server runs at: `http://127.0.0.1:8000`

Interactive API docs: `http://127.0.0.1:8000/docs`

---

## API Reference

### Health

| Method | Route | Description |
|---|---|---|
| GET | `/health` | Check server status |

### Auth

| Method | Route | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and receive JWT token |

### Transactions

| Method | Route | Description |
|---|---|---|
| POST | `/transactions` | Add income or expense |
| GET | `/transactions` | Fetch all transactions (filterable) |
| GET | `/transactions/{id}` | Fetch single transaction |
| PATCH | `/transactions/{id}` | Update a transaction |
| DELETE | `/transactions/{id}` | Delete a transaction |

**Query filters for `GET /transactions`:**
```
?category=food
?start_date=2024-01-01&end_date=2024-01-31
```

### Budgets

| Method | Route | Description |
|---|---|---|
| POST | `/budgets` | Create a monthly budget |
| GET | `/budgets` | List all budgets |
| GET | `/budgets/{id}` | Get a single budget |

### Analytics

| Method | Route | Description |
|---|---|---|
| GET | `/analytics/summary` | Total income, expenses, and balance |
| GET | `/analytics/trends` | Monthly income vs expense breakdown |
| GET | `/analytics/advice` | AI-powered spending tips |

---

## Authentication

All routes except `/health`, `/auth/register`, and `/auth/login` require a Bearer token.

**Step 1 — Login:**
```bash
POST /auth/login
{
  "email": "john@example.com",
  "password": "secret123"
}
```

**Step 2 — Use token in requests:**
```bash
Authorization: Bearer <your_token>
```

In Swagger UI (`/docs`), click the **Authorize** button (🔒) and paste your token.

---

## Sample Workflow

```bash
# 1. Register
POST /auth/register
{ "name": "John", "email": "john@example.com", "password": "secret123" }

# 2. Login → copy access_token
POST /auth/login
{ "email": "john@example.com", "password": "secret123" }

# 3. Add income
POST /transactions
{ "type": "income", "category": "salary", "amount": 3000, "date": "2024-01-01" }

# 4. Add expense (auto-categorized)
POST /transactions
{ "type": "expense", "category": "auto", "amount": 15, "date": "2024-01-10", "description": "netflix subscription" }
# → category auto-set to "entertainment"

# 5. Check summary
GET /analytics/summary
# → { "total_income": 3000, "total_expenses": 15, "balance": 2985 }

# 6. Get AI advice
GET /analytics/advice
```

---

## Auto-Categorization

Set `"category": "auto"` when creating a transaction. The system matches the description against keyword rules:

| Category | Keywords |
|---|---|
| food | restaurant, cafe, pizza, lunch, dinner, grocery |
| transport | uber, taxi, bus, metro, fuel, parking |
| utilities | electricity, water, internet, phone, bill |
| entertainment | netflix, spotify, cinema, movie, game |
| health | pharmacy, doctor, hospital, gym |
| shopping | amazon, mall, clothes, store |

---

## Running Tests

Tests use SQLite in-memory — no PostgreSQL required.

```bash
pytest tests/ -v
```

Expected output:

```
tests/test_endpoints.py::test_health                  PASSED
tests/test_endpoints.py::test_register                PASSED
tests/test_endpoints.py::test_register_duplicate      PASSED
tests/test_endpoints.py::test_login                   PASSED
tests/test_endpoints.py::test_login_invalid           PASSED
tests/test_endpoints.py::test_create_transaction      PASSED
tests/test_endpoints.py::test_get_transactions        PASSED
tests/test_endpoints.py::test_get_transaction_by_id   PASSED
tests/test_endpoints.py::test_update_transaction      PASSED
tests/test_endpoints.py::test_delete_transaction      PASSED
tests/test_endpoints.py::test_summary                 PASSED

11 passed
```

---

## Key Design Decisions

**MVC + Services layer** — Routes only define URLs. Controllers handle dependency injection. Services contain all business logic. Models define DB structure. Clean separation makes each layer independently testable.

**Async throughout** — All DB operations use `async/await` with SQLAlchemy async engine + asyncpg. The server handles concurrent requests without blocking on I/O.

**JWT stateless auth** — No server-side sessions. The token carries the user ID and expiry — verified on every request by decoding with the secret key.

**Direct bcrypt (no passlib)** — `passlib 1.7.4` is incompatible with `bcrypt >= 4.0`. Using `bcrypt` directly removes the broken abstraction layer.

**Dependency injection for DB sessions** — FastAPI's `Depends(get_db)` creates a new async session per request and closes it automatically — no manual session management.

---

## Environment Variables

| Variable | Description | Default |
|---|---|---|
| `DATABASE_URL` | PostgreSQL async connection string | — |
| `SECRET_KEY` | JWT signing secret | — |
| `ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry | `30` |

---

## License

This project is part of a Python Backend Developer upskilling program.
