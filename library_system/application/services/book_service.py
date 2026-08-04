from domain.entities.book import Book


class BookService:

    def __init__(self, book_repository):
        self.book_repository = book_repository

    def add_book(self, title, author, isbn, total_copies):
        book = Book(
            book_id=None,
            title=title,
            author=author,
            isbn=isbn,
            total_copies=total_copies,
        )
        return self.book_repository.add(book)

    def get_book(self, book_id):
        book = self.book_repository.get_by_id(book_id)
        if book is None:
            raise ValueError("Book not found")
        return book

    def list_books(self):
        return self.book_repository.get_all()

    def search_books(self, keyword):
        return self.book_repository.search(keyword)

    def update_book(self, book_id, title, author, isbn, total_copies):
        book = self.get_book(book_id)
        book.title = title
        book.author = author
        book.isbn = isbn
        book.total_copies = total_copies
        return self.book_repository.update(book)

    def delete_book(self, book_id):
        self.book_repository.delete(book_id)