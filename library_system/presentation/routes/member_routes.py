from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from infrastructure.database.connection import get_db
from infrastructure.repositories.member_repo_impl import MemberRepositoryImpl
from application.services.member_service import MemberService
from presentation.schemas.member_schema import MemberCreateSchema, MemberResponseSchema

router = APIRouter(prefix="/members", tags=["Members"])


def get_member_service(db: Session = Depends(get_db)):
    repository = MemberRepositoryImpl(db)
    return MemberService(repository)


@router.post("/", response_model=MemberResponseSchema)
def create_member(member_data: MemberCreateSchema, service: MemberService = Depends(get_member_service)):
    member = service.add_member(
        name=member_data.name,
        email=member_data.email,
        phone=member_data.phone,
    )
    return member


@router.get("/", response_model=list[MemberResponseSchema])
def list_members(service: MemberService = Depends(get_member_service)):
    return service.list_members()


@router.get("/{member_id}", response_model=MemberResponseSchema)
def get_member(member_id: int, service: MemberService = Depends(get_member_service)):
    try:
        return service.get_member(member_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{member_id}")
def delete_member(member_id: int, service: MemberService = Depends(get_member_service)):
    try:
        service.delete_member(member_id)
        return {"message": "Member deleted successfully"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))