#데이터베이스 테이블의 메타데이터(이름, 구조 등) 설정하는 영역에만 관여한다.
#모든 테이블의 규칙
#모든 모델이 상속받을 규칙을 정의
from typing import Any
from sqlalchemy.orm import DeclarativeBase, declared_attr

class Base(DeclarativeBase):
    id: Any
    __name__: str

    # 테이블 이름을 클래스명(소문자)으로 자동 생성
    @declared_attr
    def __tablename__(cls) -> str:
        return cls.__name__.lower()
    

    """
    Alembic은 데이터베이스를 자동으로 관리해주지만, 프로젝트 폴더 여기저기에 흩어져 있는 models/user.py, models/review.py 같은 파일들을 일일이 찾아다니지 않습니다.

Alembic이 확인하는 곳은 딱 한 군데, env.py라는 설정 파일에 등록된 target_metadata뿐입니다.
    Alembic의 env.py는 복잡하게 여기저기 뒤질 필요 없이 이렇게 말합니다.

"야, app.db.base 가서 Base 가져와. 거기 metadata 장부에 적힌 대로 DB 테이블 다 만들어버려!"
    """
