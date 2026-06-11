from fastapi import FastAPI
from app.database import engine, Base
from app.routers import users, tasks

# Creates all tables in the DB based on your models (safe to run multiple times)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="A production-ready REST API with JWT authentication and full task CRUD",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Task Manager API is running"}