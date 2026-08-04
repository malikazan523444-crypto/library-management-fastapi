from domain.interfaces.book_repository import BookRepository
from domain.entities.book import Book
from infrastructure.database.models import BookModel


class BookRepositoryImpl(BookRepository):

    def __init__(self, db_session):
        self.db = db_session

    @staticmethod
    def _to_entity(model):
        book = Book(
            book_id=model.id,
            title=model.title,
            author=model.author,
            isbn=model.isbn,
            total_copies=model.total_copies,
        )
        book.available_copies = model.available_copies
        return book

    def add(self, book):
        model = BookModel(
            title=book.title,
            author=book.author,
            isbn=book.isbn,
            total_copies=book.total_copies,
            available_copies=book.available_copies,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self._to_entity(model)

    def get_by_id(self, book_id):
        model = self.db.query(BookModel).filter(BookModel.id == book_id).first()
        if model is None:
            return None
        return self._to_entity(model)

    def get_all(self):
        models = self.db.query(BookModel).all()
        return [self._to_entity(m) for m in models]

    def update(self, book):
        model = self.db.query(BookModel).filter(BookModel.id == book.book_id).first()
        if model is None:
            raise ValueError("Book not found")
        model.title = book.title
        model.author = book.author
        model.isbn = book.isbn
        model.total_copies = book.total_copies
        model.available_copies = book.available_copies
        self.db.commit()
        return self._to_entity(model)

    def delete(self, book_id):
        model = self.db.query(BookModel).filter(BookModel.id == book_id).first()
        if model is None:
            raise ValueError("Book not found")
        self.db.delete(model)
        self.db.commit()

    def search(self, keyword):
        models = self.db.query(BookModel).filter(
            BookModel.title.ilike(f"%{keyword}%")
        ).all()
        return [self._to_entity(m) for m in models]