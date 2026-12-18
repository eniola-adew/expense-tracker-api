import datetime

from fastapi import FastAPI, HTTPException, status

app = FastAPI()

from src.expenses import data
from src.models import CreateExpense, Expense

expenses = [Expense.model_validate(item) for item in data]


# GET request handlers
@app.get("/api", status_code=status.HTTP_200_OK)
async def root():
    return {"message": "Expense Tracker API"}


@app.get("/api/expenses", status_code=status.HTTP_200_OK)
async def read_items() -> list[Expense]:
    return expenses


@app.get("/api/expenses/{item_id}", status_code=status.HTTP_200_OK)
async def read_item(item_id: int) -> Expense:
    expense = next((e for e in expenses if e.id == item_id), None)
    if expense is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return expense


# POST request handler
@app.post("/api/expenses", status_code=status.HTTP_201_CREATED, response_model=Expense)
async def create_item(expense: CreateExpense) -> Expense:

    highest_id = max(expenses, key=lambda e: e.id).id
    current_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    new_expense = Expense(
        id=highest_id + 1 if highest_id else 1,
        created_at=current_date,
        updated_at=current_date,
        **expense.model_dump(),
    )

    expenses.append(new_expense)
    return new_expense


# PUT request handler
@app.put(
    "/api/expenses/{item_id}", status_code=status.HTTP_200_OK, response_model=Expense
)
async def update_item(item_id: int, expense: CreateExpense) -> Expense:
    existing_expense = next((e for e in expenses if e.id == item_id), None)
    if existing_expense is None:
        raise HTTPException(status_code=404, detail="Item not found")
    updated_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    updated_expense = Expense(
        id=item_id,
        **expense.model_dump(),
        created_at=existing_expense.created_at,
        updated_at=updated_date,
    )
    expenses[expenses.index(existing_expense)] = updated_expense
    return updated_expense


# DELETE request handler
@app.delete("/api/expenses/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_item(item_id: int) -> None:
    expense = next((e for e in expenses if e.id == item_id), None)
    if expense is None:
        raise HTTPException(status_code=404, detail="Item not found")
    expenses.remove(expense)
