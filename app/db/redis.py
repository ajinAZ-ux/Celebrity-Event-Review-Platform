import redis.asyncio as redis
from app.core.config import settings


class RedisClient:
    def __init__(self):
        self.redis: aioredis.Redis | None = None
        self.enabled: bool = bool(getattr(settings, "REDIS_URL", None))

    async def connect(self):
        if not self.enabled:
            print("Redis disabled")
            return

        try:
            self.redis = await aioredis.from_url(
                settings.REDIS_URL,
                encoding="utf-8",
                decode_responses=True,
                max_connections=20
            )
            print("Connected to Redis")
        except Exception as e:
            print(f"Redis connection failed: {e}")
            self.redis = None
            self.enabled = False

    async def close(self):
        if self.redis:
            await self.redis.close()

    async def update_schedule_stats(self, schedule_id: int, rating: int):
        if not self.redis:
            return  # 🔥 Redis 없으면 그냥 스킵

        key = f"schedule:stats:{schedule_id}"

        async with self.redis.pipeline(transaction=True) as pipe:
            await pipe.hincrby(key, "review_count", 1)
            await pipe.hincrbyfloat(key, "rating_sum", float(rating))
            await pipe.execute()


redis_client = RedisClient()