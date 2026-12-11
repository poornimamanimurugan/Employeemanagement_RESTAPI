from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI

from app.database import create_tables
from app.routers import employees

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield


app = FastAPI(
    title="Employee Management API",
    description="""
    A Python REST API for managing employee records.

    Features:
    - Create employees
    - View employees
    - Update employee information
    - Delete employees
    - API key authentication
    - SQLite database storage
    """,
    version="1.0.0",
    lifespan=lifespan,
)


app.include_router(employees.router)


@app.get("/")
def home():
    return {
        "message": "Employee Management API is running",
        "version": "1.0.0",
        "documentation": "/docs",
    }
