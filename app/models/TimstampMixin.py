class TimestampMixin:
    # 처음 장부 만들 때 시간 자동 기록
    created_at: Mapped[datetime] = mapped_column(
        DateTime, 
        server_default=func.now()
    )
    # 수정될 때마다 SQLAlchemy가 알아서 시간을 새로 박아줌
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, 
        server_default=func.now(), 
        onupdate=func.now()
    )