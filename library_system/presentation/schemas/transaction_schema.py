from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class IssueBookSchema(BaseModel):
    book_id: int
    member_id: int


class TransactionResponseSchema(BaseModel):
    transaction_id: int
    book_id: int
    member_id: int
    issue_date: datetime
    due_date: datetime
    return_date: Optional[datetime] = None
    fine_amount: float
    status: str

    class Config:
        from_attributes = True