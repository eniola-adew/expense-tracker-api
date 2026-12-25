from fastapi import FastAPI

from src.auth.routes import router as auth_router
from src.expenses.routes import router as expenses_router

app = FastAPI()
app.include_router(expenses_router, prefix="/api/expenses")
app.include_router(auth_router, prefix="/api/auth")
