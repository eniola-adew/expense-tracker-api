from fastapi import FastAPI, HTTPException, status

app = FastAPI()

from src.expenses import data
from src.models import CreateExpense, Expense

expenses = [Expense.model_validate(item) for item in data]


# get request handlers
@app.get("/")
async def root():
    return {"message": "Expense Tracker API"}


@app.get("/api/expenses", status_code=status.HTTP_200_OK)
async def read_items() -> list[Expense]:
    return expenses


@app.get("/api/expenses/{item_id}")
async def read_item(item_id: int):
    if not any(e.id == item_id for e in expenses):
        raise HTTPException(status_code=404, detail="Item not found")
    expense = next((p for p in expenses if p.id == item_id), None)
    return expense


@app.post("/api/expenses", status_code=status.HTTP_201_CREATED, response_model=Expense)
async def create_item(expense: CreateExpense):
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
