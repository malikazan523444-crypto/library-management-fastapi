from domain.interfaces.transaction_repository import TransactionRepository
from domain.entities.transaction import Transaction
from infrastructure.database.models import TransactionModel


class TransactionRepositoryImpl(TransactionRepository):

    def __init__(self, db_session):
        self.db = db_session

    def _to_entity(self, model):
        transaction = Transaction(
            transaction_id=model.id,
            book_id=model.book_id,
            member_id=model.member_id,
            issue_date=model.issue_date,
        )
        transaction.due_date = model.due_date
        transaction.return_date = model.return_date
        transaction.fine_amount = model.fine_amount
        transaction.status = model.status
        return transaction

    def add(self, transaction):
        model = TransactionModel(
            book_id=transaction.book_id,
            member_id=transaction.member_id,
            issue_date=transaction.issue_date,
            due_date=transaction.due_date,
            return_date=transaction.return_date,
            fine_amount=transaction.fine_amount,
            status=transaction.status,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self._to_entity(model)

    def get_by_id(self, transaction_id):
        model = self.db.query(TransactionModel).filter(
            TransactionModel.id == transaction_id
        ).first()
        if model is None:
            return None
        return self._to_entity(model)

    def get_all(self):
        models = self.db.query(TransactionModel).all()
        return [self._to_entity(m) for m in models]

    def get_by_member(self, member_id):
        models = self.db.query(TransactionModel).filter(
            TransactionModel.member_id == member_id
        ).all()
        return [self._to_entity(m) for m in models]

    def update(self, transaction):
        model = self.db.query(TransactionModel).filter(
            TransactionModel.id == transaction.transaction_id
        ).first()
        if model is None:
            raise ValueError("Transaction not found")
        model.return_date = transaction.return_date
        model.fine_amount = transaction.fine_amount
        model.status = transaction.status
        self.db.commit()
        return self._to_entity(model)