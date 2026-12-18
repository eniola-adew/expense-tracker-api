from pydantic import BaseModel


class Expense(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    date: str


class CreateExpense(BaseModel):
    title: str
    amount: float
    category: str
