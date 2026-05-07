from pydantic import BaseModel, EmailStr
from uuid import UUID

# 회원가입 시 받을 데이터
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    nickname: str

# API 응답 데이터 (비밀번호 제외)
class UserOut(BaseModel):
    id: UUID
    email: EmailStr
    nickname: str
    is_active: bool

    class Config:
        from_attributes = True