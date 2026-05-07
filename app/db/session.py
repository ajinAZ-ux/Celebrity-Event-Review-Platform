"""
하드웨어 자원(RAM, CPU 스레드)을 효율적으로 쓰기 위한 비동기 커넥션 풀을 설정

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.core.config import settings

# HW 성능 이치: 
# 1. pool_size: 하드웨어 코어 수에 맞춰 동시 커넥션 유지.
# 2. max_overflow: 갑작스러운 트래픽 폭발 시 임시로 허용할 커넥션 수.
engine = create_async_engine(
    settings.SQLALCHEMY_DATABASE_URI,
    pool_pre_ping=True,       # 연결 유효성 체크 (Zombie Connection 방지)
    pool_size=20,             # 기본 커넥션 유지 수
    max_overflow=10,          # 트래픽 폭증 시 추가 허용치
    echo=False                # 운영 환경에서는 로그를 꺼서 CPU 자원 절약
)

# 비동기 세션 팩토리
SessionLocal = async_sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False    # 비동기 환경에서 객체 재사용성 높임
)

"""
#엔진 및 세션 생성 
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# Writer DB
engine = create_async_engine(settings.DATABASE_URL, echo=True)

# Reader DB (선택)
reader_engine = create_async_engine(settings.READER_DATABASE_URL, echo=True)

# 세션 팩토리
SessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)