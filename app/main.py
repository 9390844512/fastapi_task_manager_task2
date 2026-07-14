from fastapi import FastAPI

from app import auth, models, tasks
from app.database import engine

# Create database tables automatically.
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Task Manager - Task 2",
    description=(
        "Task Manager API with user registration, "
        "login, JWT authentication and authorization."
    ),
    version="2.0.0",
)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Welcome to Task Manager API",
        "documentation": "/docs",
    }


@app.get("/health", tags=["Home"])
def health_check():
    return {
        "status": "API is running successfully"
    }


app.include_router(auth.router)
app.include_router(tasks.router)