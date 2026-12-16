from sqlalchemy import text
from fastapi import FastAPI

from digital_banking_management_system.core.config import settings
from digital_banking_management_system.core.database import engine

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)

@app.get("/")
def root():
    return {
        "message" : "Digital Banking API is running"
    }

@app.get("/health/database")
def database_health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    
    return {
        "database" : "connected",
        "status" : "healty"
    }