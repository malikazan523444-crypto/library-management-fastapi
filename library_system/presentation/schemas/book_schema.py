from pydantic import BaseModel


class BookCreateSchema(BaseModel):
    title: str
    author: str
    isbn: str
    total_copies: int


class BookResponseSchema(BaseModel):
    book_id: int
    title: str
    author: str
    isbn: str
    total_copies: int
    available_copies: int

    class Config:
        from_attributes = True