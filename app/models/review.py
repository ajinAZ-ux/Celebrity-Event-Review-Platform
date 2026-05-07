import uuid
from datetime import datetime
from sqlalchemy import String, ForeignKey, DateTime, SmallInteger, BigInteger
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base_class import Base
from app.models.TimestampMixin import TimestampMixin

#별점은 일단 규격만 만들어놓고 나중에 내용물 갈아끼우는 형식으로 사용 가능. 감정점수, 추천여부, 데이터가치 보존(만족도) 갈아끼우기 가능.


class Review(Base, imestampMixin):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    schedule_id: Mapped[int] = mapped_column(ForeignKey("schedules.id", ondelete="CASCADE"), index=True)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), index=True)
    
    # [HW 성능] 1~5점 데이터는 SmallInteger 유지
    rating: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    content: Mapped[str] = mapped_column(String(1000), nullable=False) # 너무 길지 않게 제한
    
    # [추가] 신뢰성과 반응
    image_url: Mapped[str] = mapped_column(String, nullable=True) 
    like_count: Mapped[int] = mapped_column(Integer, server_default="0") # 역정규화로 조회 성능 확보
    is_verified: Mapped[bool] = mapped_column(default=False) # 티켓 인증 여부
    
    # [추가] 관리용 상태값
    status: Mapped[str] = mapped_column(String(20), server_default="PUBLISHED") # 혹은 SmallInteger


    # Relationships
    schedule: Mapped["Schedule"] = relationship(back_populates="reviews")
    user: Mapped["User"] = relationship(back_populates="reviews")