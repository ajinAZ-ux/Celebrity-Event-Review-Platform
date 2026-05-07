import uuid
from sqlalchemy import String, ForeignKey, DateTime, Integer, Numeric, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db.base_class import Base
from app.models.TimestampMixin import TimestampMixin


class Schedule(Base, TimestampMixin):
    # HW 성능: BigInt PK는 UUID보다 조인 성능이 빠름 (그리드 대량 조회 최적화)
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    artist_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("artists.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    start_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    category: Mapped[str] = mapped_column(String(20)) # CONCERT, BROADCAST
    
    # [역정규화 필드] 폭발적 트래픽 시 COUNT/AVG 연산을 방지하여 CPU 사이클 보존
    avg_rating: Mapped[float] = mapped_column(Numeric(3, 2), server_default="0.00")
    review_count: Mapped[int] = mapped_column(Integer, server_default="0")

    artist: Mapped["Artist"] = relationship(back_populates="schedules")
    reviews: Mapped[list["Review"]] = relationship(back_populates="schedule", cascade="all, delete-orphan")
    detail: Mapped["ScheduleDetail"] = relationship(back_populates="schedule", uselist=False, cascade="all, delete-orphan")

    # [인덱스 전략] 최신순 조회를 위한 내림차순 복합 인덱스
    __table_args__ = (
        Index("ix_schedule_start_at_desc", start_at.desc()),
    )


class ScheduleDetail(Base):
    __tablename__ = "schedule_details"

    schedule_id: Mapped[int] = mapped_column(ForeignKey("schedules.id"), primary_key=True)
    
    # 공통 상세
    content: Mapped[str] = mapped_column(String, nullable=True) 

    # 콘서트용 (nullable=True로 비워둘 수 있게!)
    ticket_url: Mapped[str] = mapped_column(String, nullable=True)
    venue_name: Mapped[str] = mapped_column(String, nullable=True) # 올림픽홀 등

    # 방송용 (nullable=True)
    channel: Mapped[str] = mapped_column(String, nullable=True) # Mnet, SBS 등
    program_name: Mapped[str] = mapped_column(String, nullable=True) # 엠카운트다운 등

    schedule: Mapped["Schedule"] = relationship(back_populates="detail")

class Schedule(Base):
    # HW 성능: BigInt PK는 UUID보다 조인 성능이 빠름 (그리드 대량 조회 최적화)
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    artist_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("artists.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    start_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, index=True)
    category: Mapped[str] = mapped_column(String(20)) # CONCERT, BROADCAST
    
    # [역정규화 필드] 폭발적 트래픽 시 COUNT/AVG 연산을 방지하여 CPU 사이클 보존
    avg_rating: Mapped[float] = mapped_column(Numeric(3, 2), server_default="0.00")
    review_count: Mapped[int] = mapped_column(Integer, server_default="0")

    artist: Mapped["Artist"] = relationship(back_populates="schedules")
    reviews: Mapped[list["Review"]] = relationship(back_populates="schedule", cascade="all, delete-orphan")
    detail: Mapped["ScheduleDetail"] = relationship(back_populates="schedule", uselist=False, cascade="all, delete-orphan")

    # [인덱스 전략] 최신순 조회를 위한 내림차순 복합 인덱스
    __table_args__ = (
        Index("ix_schedule_start_at_desc", start_at.desc()),
    )


class ScheduleDetail(Base):
    __tablename__ = "schedule_details"

    schedule_id: Mapped[int] = mapped_column(ForeignKey("schedules.id"), primary_key=True)
    
    # 공통 상세
    content: Mapped[str] = mapped_column(String, nullable=True) 

    # 콘서트용 (nullable=True로 비워둘 수 있게!)
    ticket_url: Mapped[str] = mapped_column(String, nullable=True)
    venue_name: Mapped[str] = mapped_column(String, nullable=True) # 올림픽홀 등

    # 방송용 (nullable=True)
    channel: Mapped[str] = mapped_column(String, nullable=True) # Mnet, SBS 등
    program_name: Mapped[str] = mapped_column(String, nullable=True) # 엠카운트다운 등

    schedule: Mapped["Schedule"] = relationship(back_populates="detail")