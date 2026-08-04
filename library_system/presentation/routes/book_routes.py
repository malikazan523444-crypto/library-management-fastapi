from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from infrastructure.database.connection import get_db
from infrastructure.repositories.book_repo_impl import BookRepositoryImpl
from application.services.book_service import BookService
from presentation.schemas.book_schema import BookCreateSchema, BookResponseSchema

router = APIRouter(prefix="/books", tags=["Books"])


def get_book_service(db: Session = Depends(get_db)):
    repository = BookRepositoryImpl(db)
    return BookService(repository)


@router.post("/", response_model=BookResponseSchema)
def create_book(book_data: BookCreateSchema, service: BookService = Depends(get_book_service)):
    book = service.add_book(
        title=book_data.title,
        author=book_data.author,
        isbn=book_data.isbn,
        total_copies=book_data.total_copies,
    )
    return book


@router.get("/", response_model=list[BookResponseSchema])
def list_books(service: BookService = Depends(get_book_service)):
    return service.list_books()


@router.get("/{book_id}", response_model=BookResponseSchema)
def get_book(book_id: int, service: BookService = Depends(get_book_service)):
    try:
        return service.get_book(book_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/search/{keyword}", response_model=list[BookResponseSchema])
def search_books(keyword: str, service: BookService = Depends(get_book_service)):
    return service.search_books(keyword)


@router.delete("/{book_id}")
def delete_book(book_id: int, service: BookService = Depends(get_book_service)):
    try:
        service.delete_book(book_id)
        return {"message": "Book deleted successfully"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))