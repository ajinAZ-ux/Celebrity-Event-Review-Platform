import aioboto3
from app.core.config import settings

class DynamoDBClient:
    def __init__(self):
        self.session = aioboto3.Session()
        self.resource = None

    async def __aenter__(self):
        # AWS 인프라 최적화: 필요한 시점에 세션을 열어 리소스 관리
        self.resource = await self.session.resource(
            'dynamodb',
            region_name=settings.AWS_REGION,
            aws_access_key_id=settings.AWS_ACCESS_KEY,
            aws_secret_access_key=settings.AWS_SECRET_KEY,
            endpoint_url=settings.DYNAMODB_URL  # 로컬 테스트용
        ).__aenter__()
        return self.resource

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.resource.__aexit__(exc_type, exc_val, exc_tb)

# 사용 예시: 서비스 레이어에서 async with dynamo_client as resource 형태로 사용
dynamo_client = DynamoDBClient()