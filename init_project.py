import os

# 1. 생성할 디렉터리 목록
directories = [
    "app/api/v1/endpoints",
    "app/core",
    "app/db",
    "app/models",
    "app/schemas",
    "app/crud",
    "app/services",
    "app/tasks",
    "app/middleware",
    "migrations",
    "scripts",
    "tests",
]

# 2. 생성할 빈 파일 목록
files = [
    "app/__init__.py",
    "app/main.py",
    "app/api/__init__.py",
    "app/api/deps.py",
    "app/api/v1/__init__.py",
    "app/api/v1/api.py",
    "app/core/__init__.py",
    "app/core/config.py",
    "app/core/security.py",
    "app/core/logging.py",
    "app/core/cache.py",
    "app/db/__init__.py",
    "app/db/session.py",
    "app/db/redis.py",
    "app/db/base.py",
    "app/db/base_class.py",
    "app/models/__init__.py",
    "app/models/user.py",
    "app/models/artist.py",
    "app/models/schedule.py",
    "app/models/review.py",
    "app/schemas/__init__.py",
    "app/crud/__init__.py",
    "app/services/__init__.py",
    "app/tasks/__init__.py",
    "app/tasks/worker.py",
    "app/tasks/stream_tasks.py",
    "app/tasks/batch_tasks.py",
    "app/middleware/__init__.py",
    "app/middleware/rate_limit.py",
    "app/middleware/prometheus.py",
    ".env",
    "alembic.ini",
    "docker-compose.yml",
    "Dockerfile",
    "pyproject.toml",
    "gunicorn_conf.py",
]

# 3. 일부 핵심 파일에 들어갈 초기 내용 (Boilerplate)
initial_contents = {
    "app/main.py": """from fastapi import FastAPI
from app.api.v1.api import api_router

app = FastAPI(title="High-Traffic Idol Schedule Service")

@app.on_event("startup")
async def startup_event():
    # Redis/Kafka 연결 로직 등
    pass

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok"}
""",
    "app/core/config.py": """from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Idol-Schedule-Backend"
    DATABASE_URL: str = "postgresql+asyncpg://user:pass@localhost:5432/dbname"
    READER_DATABASE_URL: str = "postgresql+asyncpg://user:pass@localhost:5432/dbname_read"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    class Config:
        env_file = ".env"

settings = Settings()
""",
    "app/db/base_class.py": """from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.sql import func
from datetime import datetime

class Base(DeclarativeBase):
    pass

class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now())
""",
    "Dockerfile": """FROM python:3.10-slim-bullseye
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends gcc libpq-dev && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["gunicorn", "-k", "uvicorn.workers.UvicornH11Worker", "-c", "gunicorn_conf.py", "app.main:app"]
"""
}

def create_project():
    # 폴더 생성
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Directory created: {directory}")

    # 파일 생성
    for file_path in files:
        with open(file_path, "w", encoding="utf-8") as f:
            # 초기 내용이 정의된 파일이면 내용을 채움
            if file_path in initial_contents:
                f.write(initial_contents[file_path])
            print(f"File created: {file_path}")

    print("\\n🚀 Project structure has been generated successfully!")

if __name__ == "__main__":
    create_project()