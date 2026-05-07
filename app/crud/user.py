from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import get_password_hash
import uuid

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, obj_in: UserCreate):
    # 실제 운영 환경이라면 uuid.uuid7() 사용 권장
    # (uuid v7 라이브러리가 설치되어 있다는 가정)
    new_uuid = uuid.uuid4() # 일단 구조상 uuid4로 두되, 실전선 v7 교체
    
    db_obj = User(
        id=new_uuid,
        email=obj_in.email,
        nickname=obj_in.nickname,
        hashed_password=get_password_hash(obj_in.password),
        is_active=True
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj