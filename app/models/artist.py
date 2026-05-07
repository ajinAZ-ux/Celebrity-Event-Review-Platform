import uuid
from sqlalchemy import String, ForeignKey, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base_class import Base
from app.models.TimestampMixin import TimestampMixin


class Agency(Base):
    __tablename__ = "agencies"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    location: Mapped[str] = mapped_column(String, nullable=True)
    
    # 이 소속사에 소속된 아티스트들 목록 (실을 연결)
    artists: Mapped[list["Artist"]] = relationship(back_populates="agency")

class Artist(Base, TimestampMixin):
    __tablename__ = "artists"
    
    # 1. 고유 식별표
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    
    # 2. 핵심 정보 (기존 내용 유지)
    name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    description: Mapped[str] = mapped_column(String, nullable=True)
    debut_date: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    image_url: Mapped[str] = mapped_column(String, nullable=True)
    
    # 3. 상태 및 소속 (새로 추가된 것들)
    is_active: Mapped[bool] = mapped_column(default=True) # 활동 여부
    agency_id: Mapped[int] = mapped_column(ForeignKey("agencies.id")) # 소속사 장부 번호
    
    # 4. 관계 이름표 (다른 장부로 건너가는 하이퍼링크)
    agency: Mapped["Agency"] = relationship(back_populates="artists")
    sns_links: Mapped[list["ArtistSNS"]] = relationship(back_populates="artist")
    schedules: Mapped[list["Schedule"]] = relationship(back_populates="artist")
    favorited_by: Mapped[list["UserFavorite"]] = relationship(back_populates="artist")

 class ArtistSNS(Base):
    id: Mapped[int] = mapped_column(primary_key=True)
    artist_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("artist.id"))
    platform_name: Mapped[str] = mapped_column(String(20)) # 'Instagram', 'Twitter' 등 정보받을대 입구 처리 방식 사용예정. Enum사용 안함.
    url: Mapped[str] = mapped_column(String)
    
    artist: Mapped["Artist"] = relationship(back_populates="sns_links")



#실험용 TimestampMixin 1. 쓰기 지연시간, 인덱스 크기와 메모리 점유, 'Index-only Scan'의 파괴력 확인
class UserFavorite(Base, TimestampMixin):
    __tablename__ = "user_favorites"
    
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    artist_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("artists.id", ondelete="CASCADE"), primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # [엔지니어링 이치] 복합 PK (user_id, artist_id) 설정으로 Index-only Scan 유도. 
    # 우측 Quick Navigation 조회 시 테이블 Heap 영역에 접근하지 않고 RAM 인덱스만 읽어 반환.
    user: Mapped["User"] = relationship(back_populates="favorites")
    artist: Mapped["Artist"] = relationship(back_populates="favorited_by")

"""
    Agency (할아버지 장부): 아티스트들을 거느림.

Artist (중심 장부): 모든 정보의 핵심. 소속사 번호(agency_id)를 품고 있음.

ArtistSNS (상세 장부 1): 아티스트의 인스타, 트위터 주소 보관.

Schedule (상세 장부 2): 아티스트의 공연 일정 보관.

UserFavorite (관계 장부): 어떤 팬이 이 아티스트를 찜했는지 보관.
"""