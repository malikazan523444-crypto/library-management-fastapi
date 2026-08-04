class Member:
    def __init__(self, member_id, name, email, phone):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.borrowed_books_count = 0
        self.max_allowed_books = 3

    def can_borrow(self):
        return self.borrowed_books_count < self.max_allowed_books

    def borrow_book(self):
        if not self.can_borrow():
            raise ValueError("Member has reached maximum borrow limit")
        self.borrowed_books_count += 1

    def return_book(self):
        if self.borrowed_books_count <= 0:
            raise ValueError("No books to return")
        self.borrowed_books_count -= 1