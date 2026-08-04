from pydantic import BaseModel


class MemberCreateSchema(BaseModel):
    name: str
    email: str
    phone: str


class MemberResponseSchema(BaseModel):
    member_id: int
    name: str
    email: str
    phone: str

    class Config:
        from_attributes = True