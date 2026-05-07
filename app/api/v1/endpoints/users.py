from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api import deps  # get_db가 정의된 곳
from app.schemas.user import UserCreate, UserOut
from app.crud import crud_user

router = APIRouter()

@router.post("/signup", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def signup(
    user_in: UserCreate,
    db: Session = Depends(deps.get_db)
):
    # 1. 중복 체크 (이메일)
    user = crud_user.get_user_by_email(db, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="이미 사용 중인 이메일입니다."
        )
    
    # 2. 유저 생성
    new_user = crud_user.create_user(db, obj_in=user_in)
    return new_user


