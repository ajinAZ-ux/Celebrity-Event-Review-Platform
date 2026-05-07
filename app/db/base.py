
#base.py:  흩어져 있는 테이블을 다른곳에서 사용할수 있도록 관리하는 중간지대 
# 순환참조 방지
# 폴더별로 쪼개놓은 models/*.py들을 Alembic(마이그레이션 도구)이 한 번에 인식하게 만드는 통로
# 이게 없으면 DB 테이블 생성안됨.

# Alembic이 모든 모델을 인식할 수 있도록 여기서 import
from app.db.base_class import Base  # noqa
from app.models.user import User  # noqa
from app.models.artist import Artist, UserFavorite  # noqa
from app.models.schedule import Schedule  # noqa
from app.models.review import Review  # noqa

# 이후 alembic의 env.py에서 'from app.db.base import Base'를 호출하여
# target_metadata = Base.metadata로 설정합니다.