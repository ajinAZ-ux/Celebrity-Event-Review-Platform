#Dpends(get_db), API 요청마다 DB 세션을 열고 닫아줍니다.
#데이터베이스의 생명주기 관리, DB를 사용하기 위한 필요한 도구 모음들.
# import aioboto3
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import SessionLocal
from app.db.redis import redis_client
from app.core.config import settings

# PostgreSQL 세션 주입
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session

# Redis 클라이언트 주입
async def get_redis():
    return redis_client.redis

# 3. DynamoDB (aioboto3 예시)
# 세션을 매번 만드는 것보다 리소스를 재사용하는 것이 효율적입니다
# 
# dynamo_session = aioboto3.Session()

async def get_dynamodb():
    # settings에 정의된 변수명을 사용하여 하드코딩 제거!
    async with dynamo_session.resource(
        "dynamodb", 
        region_name=settings.AWS_REGION,
        aws_access_key_id=settings.AWS_ACCESS_KEY,
        aws_secret_access_key=settings.AWS_SECRET_KEY,
        endpoint_url=settings.DYNAMODB_URL  # 로컬 테스트용 (없으면 None 처리됨)
    ) as dymano:
        yield dynamo