from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class Expense(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    amount: Decimal
    category: str
    created_at: datetime
    updated_at: datetime


class CreateExpense(BaseModel):
    title: str
    amount: Decimal
    category: str
