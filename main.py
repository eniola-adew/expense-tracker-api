from datetime import UTC, datetime

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.db.db_models import Expense as DBExpense
from src.models import CreateExpense, Expense

app = FastAPI()


# GET request handlers
@app.get("/api", status_code=status.HTTP_200_OK)
async def root():
    return {"message": "Expense Tracker API"}


@app.get("/api/expenses", status_code=status.HTTP_200_OK)
async def read_items(db: Session = Depends(get_db)) -> list[Expense]:
    statement = select(DBExpense)
    expenses = db.scalars(statement).all()
    return [Expense.model_validate(expense) for expense in expenses]


@app.get("/api/expenses/{item_id}", status_code=status.HTTP_200_OK)
async def read_item(item_id: int, db: Session = Depends(get_db)) -> Expense:
    expense = db.get(DBExpense, item_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Item not found")

    return Expense.model_validate(expense)


# POST request handler
@app.post("/api/expenses", status_code=status.HTTP_201_CREATED, response_model=Expense)
async def create_item(expense: CreateExpense, db: Session = Depends(get_db)) -> Expense:
    new_expense = DBExpense(
        **expense.model_dump(),
        created_at=datetime.now(UTC),
        updated_at=datetime.now(UTC),
    )

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return Expense.model_validate(new_expense)


# PUT request handler
@app.put(
    "/api/expenses/{item_id}", status_code=status.HTTP_200_OK, response_model=Expense
)
async def update_item(
    item_id: int, expense: CreateExpense, db: Session = Depends(get_db)
) -> Expense:
    existing_expense = db.get(DBExpense, item_id)

    if existing_expense is None:
        raise HTTPException(status_code=404, detail="Item not found")

    existing_expense.title = expense.title
    existing_expense.amount = expense.amount
    existing_expense.category = expense.category
    existing_expense.updated_at = datetime.now(UTC)

    db.commit()
    db.refresh(existing_expense)

    return Expense.model_validate(existing_expense)


# DELETE request handler
@app.delete("/api/expenses/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_item(item_id: int, db: Session = Depends(get_db)) -> None:
    expense = db.get(DBExpense, item_id)

    if expense is None:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(expense)
    db.commit()
