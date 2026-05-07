#세팅, 중앙관제실, 비밀번호설정값을 가져오는 핵심줄기 
#레디스 주소나, AWS리전 정보 등등

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    READER_DATABASE_URL: str
    REDIS_URL: str

    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    AWS_REGION: str
    DYNAMODB_ENDPOINT_URL: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()

