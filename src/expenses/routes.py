from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.db.database import get_db
from src.models import CreateExpense, Expense

from . import crud

router = APIRouter()


@router.get("/", response_model=list[Expense])
def read_expenses(db: Session = Depends(get_db)):
    return crud.get_expenses(db)


@router.get("/{item_id}", response_model=Expense)
def read_expense(item_id: int, db: Session = Depends(get_db)):
    expense = crud.get_expense(db, item_id)
    if not expense:
        raise HTTPException(status_code=404, detail="Item not found")
    return expense


@router.post("/", response_model=Expense, status_code=status.HTTP_201_CREATED)
def create_expense(expense: CreateExpense, db: Session = Depends(get_db)):
    return crud.create_expense(db, expense)


@router.put("/{item_id}", response_model=Expense)
def update_expense(item_id: int, expense: CreateExpense, db: Session = Depends(get_db)):
    updated = crud.update_expense(db, item_id, expense)
    if not updated:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(item_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_expense(db, item_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Item not found")
