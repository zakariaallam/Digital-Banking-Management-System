from sqlalchemy import text
from fastapi import FastAPI

from digital_banking_management_system.core.config import settings
from digital_banking_management_system.core.database import engine
from digital_banking_management_system.users.route import router as user_router
from digital_banking_management_system.accounts.route import router as compte_router

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)

app.include_router(user_router)
app.include_router(compte_router)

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