class Book:
    def __init__(self, book_id, title, author,isbn,total_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.isbn = isbn
        self.total_copies = total_copies
        self.available_copies = total_copies

    def issue_copy(self):
        if self.available_copies <= 0:
            raise ValueError("No copies available")
        self.available_copies -= 1
    def return_copy(self):
        if self.available_copies > self.total_copies:
            raise ValueError("All copies already returned")
        self.available_copies += 1

    def is_available(self):
        return self.available_copies >0

