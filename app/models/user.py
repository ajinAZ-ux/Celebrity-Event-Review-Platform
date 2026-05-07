import uuid
from datetime import datetime
from sqlalchemy import String, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base_class import Base
from app.models.TimestampMixin import TimestampMixin

#User는 이메일, 닉네임, 해시 비밀번호 등 칸이 많고 무거운 장부, 자주 안바뀜. 
#찜하기 장부는 ID두개있는 얇은 장부, 자주바뀜.(연결고리 장부)

class User(Base, TimestampMixin):
    __tablename__ = "users"
    # HW 성능: UUID v7(시간순 정렬)을 사용하면 인덱스 페이지 분할이 억제되어 
    # 삽입(INSERT) 성능이 일반 UUID 대비 비약적으로 향상됨
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4) # 실제 호출은 uuid7 권장
    # [인증] 보안을 위해 해시값으로 저장
    hashed_password: Mapped[str] = mapped_column(String, nullable=True) # 소셜가입자는 비어있을 수 있음(True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    nickname: Mapped[str] = mapped_column(String(50), nullable=False)

    is_active: Mapped[bool] = mapped_column(default=True)
    is_superuser: Mapped[bool] = mapped_column(default=False)

    # Relationships
    favorites: Mapped[list["UserFavorite"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    reviews: Mapped[list["Review"]] = relationship(back_populates="user")

class UserFavorite(Base):
    __tablename__ = "user_favorites"

    # [엔지니어링] 유저 ID와 아티스트 ID를 묶어서 복합 PK(Composite PK)로 설정
    # 이렇게 하면 한 유저가 같은 아티스트를 중복해서 '찜'하는 데이터 오염을 원천 차단함
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    artist_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("artists.id", ondelete="CASCADE"), primary_key=True)
    
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # Relationships
    user: Mapped["User"] = relationship(back_populates="favorites")
    artist: Mapped["Artist"] = relationship(back_populates="favorited_by")
