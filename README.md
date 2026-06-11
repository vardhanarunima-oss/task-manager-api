# Task Manager API

A production-ready REST API built with FastAPI, SQLite, and JWT authentication.

## Features
- User registration and login with JWT authentication
- Full CRUD operations for task management
- Each user can only access their own tasks
- Auto-generated interactive API documentation

## Tech Stack
- **FastAPI** — web framework
- **SQLAlchemy** — ORM for database operations
- **SQLite** — lightweight relational database
- **JWT** — stateless authentication via python-jose
- **bcrypt** — password hashing via passlib

## Running Locally

1. Clone the repo
2. Create a virtual environment and activate it
3. Install dependencies: `pip install -r requirements.txt`
4. Create a `.env` file with:

SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

5. Run: `uvicorn main:app --reload`
6. Visit: `http://127.0.0.1:8000/docs`

## API Endpoints

### Auth
| Method | Endpoint | Description |
|---|---|---|
| POST | /auth/register | Create a new account |
| POST | /auth/login | Login and get JWT token |

### Tasks (all require authentication)
| Method | Endpoint | Description |
|---|---|---|
| POST | /tasks/ | Create a task |
| GET | /tasks/ | Get all your tasks |
| GET | /tasks/{id} | Get one task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |