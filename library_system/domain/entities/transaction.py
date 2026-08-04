from datetime import datetime, timedelta


class Transaction:
    def __init__(self, transaction_id, book_id, member_id, issue_date=None, due_days=14):
        self.transaction_id = transaction_id
        self.book_id = book_id
        self.member_id = member_id
        self.issue_date = issue_date or datetime.now()
        self.due_date = self.issue_date + timedelta(days=due_days)
        self.return_date = None
        self.fine_amount = 0
        self.status = "issued"

    def mark_returned(self, return_date=None):
        self.return_date = return_date or datetime.now()
        self.status = "returned"
        self.fine_amount = self.calculate_fine()

    def calculate_fine(self):
        if self.return_date is None:
            return 0
        late_days = (self.return_date - self.due_date).days
        if late_days > 0:
            return late_days * 5
        return 0

    def is_overdue(self):
        if self.status == "returned":
            return False
        return datetime.now() > self.due_date