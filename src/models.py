from pydantic import BaseModel


class Expense(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    created_at: str
    updated_at: str


class CreateExpense(BaseModel):
    title: str
    amount: float
    category: str
