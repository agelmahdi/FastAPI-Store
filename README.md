# FastAPI-Store

A **FastAPI** backend for an online store demonstrating modern, async, and production-ready API practices.

[![Python](https://img.shields.io/badge/python-3.11-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.99-green)](https://fastapi.tiangolo.com/)

---

## 🚀 Project Overview

FastAPI-Store is an asynchronous REST API backend for a simple online store. It provides endpoints for:

* Users & Authentication (JWT)
* Products
* Orders & Cart
* Role-based permissions

Built with **FastAPI**, it demonstrates best practices like async database operations, Pydantic validation, dependency injection, background tasks, file uploads, caching, and testing.

---

## 📁 Project Structure

```
FastAPI-Store/
├── storeapi/             # Main app
│   ├── main.py           # FastAPI entrypoint
│   ├── config.py         # Env & settings
│   ├── database.py       # DB connection setup
│   ├── models/           # ORM models
│   ├── schemas/          # Pydantic models
│   ├── routers/          # API routers (users, products, orders)
│   ├── services/         # Business logic & CRUD
│   ├── auth/             # JWT auth & hashing
│   └── utils/            # Helpers
├── tests/                # Unit & integration tests
├── requirements.txt      # Python dependencies
├── .env.example          # Example environment variables
└── README.md             # Project docs
```

---

## ⚙️ Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/agelmahdi/FastAPI-Store.git
cd FastAPI-Store
```

2. Create a virtual environment and install dependencies:

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

3. Configure environment variables:

```
cp .env.example .env
# Update .env with your database URL and SECRET_KEY
```

4. Run database migrations (if using Alembic):

```bash
alembic upgrade head
```

5. Run the development server:

```bash
uvicorn storeapi.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` for interactive API docs.

---

## 🧩 Features

* JWT-based authentication & role-based access
* CRUD for users, products, and orders
* Async database operations (SQLAlchemy/Tortoise)
* Background tasks (email notifications)
* File uploads for product images
* Caching with Redis
* Custom exception handling
* Pytest-ready testing

---

## 🛠️ Testing

```bash
pytest tests/ --disable-warnings -v
```

---

## 🐳 Docker Deployment

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
CMD ["uvicorn", "storeapi.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

