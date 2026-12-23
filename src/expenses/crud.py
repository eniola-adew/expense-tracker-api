from datetime import UTC, datetime

from sqlalchemy.orm import Session

from src.db.db_models import Expense as DBExpense
from src.models import CreateExpense, Expense


def get_expenses(db: Session) -> list[Expense]:
    expenses = db.query(DBExpense).all()
    return [Expense.model_validate(expense) for expense in expenses]


def get_expense(db: Session, item_id: int) -> Expense | None:
    expense = db.get(DBExpense, item_id)
    return Expense.model_validate(expense) if expense else None


def create_expense(db: Session, expense: CreateExpense) -> Expense:
    new_expense = DBExpense(
        **expense.model_dump(),
        created_at=datetime.now(UTC),
        updated_at=datetime.now(UTC),
    )
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return Expense.model_validate(new_expense)


def update_expense(db: Session, item_id: int, expense: CreateExpense) -> Expense | None:
    existing_expense = db.get(DBExpense, item_id)
    if not existing_expense:
        return None
    existing_expense.title = expense.title
    existing_expense.amount = expense.amount
    existing_expense.category = expense.category
    existing_expense.updated_at = datetime.now(UTC)
    db.commit()
    db.refresh(existing_expense)
    return Expense.model_validate(existing_expense)


def delete_expense(db: Session, item_id: int) -> bool:
    expense = db.get(DBExpense, item_id)
    if not expense:
        return False
    db.delete(expense)
    db.commit()
    return True
