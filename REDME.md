# 🚀 CRUD API with FastAPI

A production-ready **CRUD API** built using **FastAPI**, following clean architecture principles, JWT-based authentication, middleware-driven security, and modular design.

This project demonstrates best practices for building scalable backend APIs using Python and FastAPI.

---

## 🧱 Tech Stack

- **Python 3.11+**
- **FastAPI**
- **SQLAlchemy (ORM)**
- **Pydantic v2**
- **MySQL / PostgreSQL**
- **JWT Authentication (Access & Refresh Tokens)**
- **Starlette Middleware**
- **Uvicorn**
- **Git & GitHub**

---

## 📂 Project Structure

fastapi_crud/
│
├── app/
│ ├── main.py
│ ├── routers/
│ │ ├── auth_routes.py
│ │ ├── user_route.py
│ │ └── home_routes.py
│ │
│ ├── controllers/
│ │ ├── user_controller.py
│ │ └── auth_controller.py
│ │
│ ├── models/
│ │ └── user.py
│ │
│ ├── schemas/
│ │ ├── user_schema.py
│ │ └── auth_schema.py
│ │
│ ├── middlewares/
│ │ └── auth_middleware.py
│ │
│ ├── utils/
│ │ ├── jwt_manager.py
│ │ └── password_manager.py
│ │
│ ├── configs/
│ │ ├── database.py
│ │ ├── constants.py
│ │ ├── endpoints.py
│ │ └── response_messages.py
│ │
│ └── core/
│ └── security.py
│
├── .env
├── requirements.txt
├── README.md
└── .gitignore


---

## ✨ Features

- ✅ User Registration & Login
- 🔐 JWT Authentication (Access Token)
- 🧠 Authentication Middleware
- 👤 User CRUD APIs
- 📄 Centralized Constants & Messages
- 🧱 Clean Controller-Service Architecture
- 🔄 Pagination Support
- ❌ Proper Error Handling
- 📦 Modular & Scalable Codebase

---

## 🔐 Authentication Flow

1. User logs in → receives **Access Token**
2. Token sent via `Authorization` header:
3. `AuthMiddleware` validates token
4. User info attached to `request.state.user`

---

## 📌 API Endpoints

### 🔑 Auth APIs

| Method | Endpoint | Description |
|------|--------|-------------|
| POST | `/api/v1/auth/register` | Register new user |
| POST | `/api/v1/auth/login` | User login |

---

### 👤 User APIs (Protected)

| Method | Endpoint | Description |
|------|--------|-------------|
| GET | `/api/v1/users?user_id=1` | Get user by ID |
| PUT | `/api/v1/users?user_id=1` | Update user |
| DELETE | `/api/v1/users?user_id=1` | Delete user |

---

## 🧪 Sample Request (GET User)

```http
GET /api/v1/users?user_id=1
Authorization: Bearer <access_token>

{
  "status_code": 200,
  "message": "User fetched successfully",
  "data": {
    "id": 1,
    "uuid": "a1b2c3d4-....",
    "full_name": "Niraj Kumar",
    "email": "niraj@gmail.com",
    "is_active": true,
    "created_at": "2025-01-01T10:00:00"
  }
}

{
  "status_code": 200,
  "message": "User fetched successfully",
  "data": {
    "id": 1,
    "uuid": "a1b2c3d4-....",
    "full_name": "Niraj Kumar",
    "email": "niraj@gmail.com",
    "is_active": true,
    "created_at": "2025-01-01T10:00:00"
  }
}


Create Virtual Environment
python -m venv crud_venv
source crud_venv/bin/activate  # Linux/Mac
crud_venv\Scripts\activate     # Windows


Install Dependencies
pip install -r requirements.txt


Run Server
uvicorn main:app --reload


http://127.0.0.1:8000/docs

