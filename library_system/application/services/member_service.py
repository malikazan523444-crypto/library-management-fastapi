from domain.entities.member import Member


class MemberService:

    def __init__(self, member_repository):
        self.member_repository = member_repository

    def add_member(self, name, email, phone):
        member = Member(
            member_id=None,
            name=name,
            email=email,
            phone=phone,
        )
        return self.member_repository.add(member)

    def get_member(self, member_id):
        member = self.member_repository.get_by_id(member_id)
        if member is None:
            raise ValueError("Member not found")
        return member

    def list_members(self):
        return self.member_repository.get_all()

    def update_member(self, member_id, name, email, phone):
        member = self.get_member(member_id)
        member.name = name
        member.email = email
        member.phone = phone
        return self.member_repository.update(member)

    def delete_member(self, member_id):
        self.member_repository.delete(member_id)