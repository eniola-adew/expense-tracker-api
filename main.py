from fastapi import FastAPI

app = FastAPI()

from src.expenses import data
from src.models import Expense

expenses = [Expense.model_validate(item) for item in data]


@app.get("/")
async def root():
    return {"message": "Expense Tracker API"}


@app.get("/api/expenses", status_code=200)
async def read_items() -> list[Expense]:
    return expenses
