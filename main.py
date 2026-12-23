from fastapi import FastAPI

from src.expenses.routes import router as expenses_router

app = FastAPI()
app.include_router(expenses_router, prefix="/api/expenses")
