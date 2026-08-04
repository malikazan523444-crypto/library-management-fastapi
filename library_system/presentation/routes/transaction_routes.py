from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from infrastructure.database.connection import get_db
from infrastructure.repositories.book_repo_impl import BookRepositoryImpl
from infrastructure.repositories.member_repo_impl import MemberRepositoryImpl
from infrastructure.repositories.transaction_repo_impl import TransactionRepositoryImpl
from application.services.issue_return_service import IssueReturnService
from presentation.schemas.transaction_schema import IssueBookSchema, TransactionResponseSchema

router = APIRouter(prefix="/transactions", tags=["Transactions"])


def get_issue_return_service(db: Session = Depends(get_db)):
    book_repo = BookRepositoryImpl(db)
    member_repo = MemberRepositoryImpl(db)
    transaction_repo = TransactionRepositoryImpl(db)
    return IssueReturnService(book_repo, member_repo, transaction_repo)


@router.post("/issue", response_model=TransactionResponseSchema)
def issue_book(data: IssueBookSchema, service: IssueReturnService = Depends(get_issue_return_service)):
    try:
        return service.issue_book(book_id=data.book_id, member_id=data.member_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/return/{transaction_id}", response_model=TransactionResponseSchema)
def return_book(transaction_id: int, service: IssueReturnService = Depends(get_issue_return_service)):
    try:
        return service.return_book(transaction_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/member/{member_id}", response_model=list[TransactionResponseSchema])
def get_member_transactions(member_id: int, service: IssueReturnService = Depends(get_issue_return_service)):
    return service.get_member_transactions(member_id)