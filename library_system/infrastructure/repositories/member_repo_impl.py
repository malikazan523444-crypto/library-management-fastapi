from domain.interfaces.member_repository import MemberRepository
from domain.entities.member import Member
from infrastructure.database.models import MemberModel


class MemberRepositoryImpl(MemberRepository):

    def __init__(self, db_session):
        self.db = db_session

    def _to_entity(self, model):
        member = Member(
            member_id=model.id,
            name=model.name,
            email=model.email,
            phone=model.phone,
        )
        member.borrowed_books_count = model.borrowed_books_count
        return member

    def add(self, member):
        model = MemberModel(
            name=member.name,
            email=member.email,
            phone=member.phone,
            borrowed_books_count=member.borrowed_books_count,
        )
        self.db.add(model)
        self.db.commit()
        self.db.refresh(model)
        return self._to_entity(model)

    def get_by_id(self, member_id):
        model = self.db.query(MemberModel).filter(MemberModel.id == member_id).first()
        if model is None:
            return None
        return self._to_entity(model)

    def get_all(self):
        models = self.db.query(MemberModel).all()
        return [self._to_entity(m) for m in models]

    def update(self, member):
        model = self.db.query(MemberModel).filter(MemberModel.id == member.member_id).first()
        if model is None:
            raise ValueError("Member not found")
        model.name = member.name
        model.email = member.email
        model.phone = member.phone
        model.borrowed_books_count = member.borrowed_books_count
        self.db.commit()
        return self._to_entity(model)

    def delete(self, member_id):
        model = self.db.query(MemberModel).filter(MemberModel.id == member_id).first()
        if model is None:
            raise ValueError("Member not found")
        self.db.delete(model)
        self.db.commit()