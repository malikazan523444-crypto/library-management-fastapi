from domain.entities.transaction import Transaction


class IssueReturnService:

    def __init__(self, book_repository, member_repository, transaction_repository):
        self.book_repository = book_repository
        self.member_repository = member_repository
        self.transaction_repository = transaction_repository

    def issue_book(self, book_id, member_id):
        book = self.book_repository.get_by_id(book_id)
        if book is None:
            raise ValueError("Book not found")

        member = self.member_repository.get_by_id(member_id)
        if member is None:
            raise ValueError("Member not found")

        if not book.is_available():
            raise ValueError("No copies available for this book")

        if not member.can_borrow():
            raise ValueError("Member has reached maximum borrow limit")

        book.issue_copy()
        member.borrow_book()

        self.book_repository.update(book)
        self.member_repository.update(member)

        transaction = Transaction(
            transaction_id=None,
            book_id=book_id,
            member_id=member_id,
        )
        return self.transaction_repository.add(transaction)

    def return_book(self, transaction_id):
        transaction = self.transaction_repository.get_by_id(transaction_id)
        if transaction is None:
            raise ValueError("Transaction not found")

        if transaction.status == "returned":
            raise ValueError("This book was already returned")

        book = self.book_repository.get_by_id(transaction.book_id)
        member = self.member_repository.get_by_id(transaction.member_id)

        transaction.mark_returned()
        book.return_copy()
        member.return_book()

        self.book_repository.update(book)
        self.member_repository.update(member)
        self.transaction_repository.update(transaction)

        return transaction

    def get_member_transactions(self, member_id):
        return self.transaction_repository.get_by_member(member_id)