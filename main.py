from fastapi import FastAPI, status

app = FastAPI()

from src.expenses import data
from src.models import CreateExpense, Expense

expenses = [Expense.model_validate(item) for item in data]


@app.get("/")
async def root():
    return {"message": "Expense Tracker API"}


@app.get("/api/expenses", status_code=status.HTTP_200_OK)
async def read_expenses() -> list[Expense]:
    return expenses


@app.post("/api/expenses", status_code=status.HTTP_201_CREATED, response_model=Expense)
async def create_expense(expense: CreateExpense):
    import datetime

    highest_id = max(expenses, key=lambda e: e.id).id
    current_date = datetime.datetime.now().strftime("%Y-%m-%d")

    new_expense = Expense(
        id=highest_id + 1 if highest_id else 1,
        date=current_date,
        **expense.model_dump(),
    )

    expenses.append(new_expense)
    return new_expense
