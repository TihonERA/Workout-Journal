from src.tests.unit.constants import DEFAULT_NAME_TEXT
from src.tests.unit.user.constants import (
    DEFAULT_EMAIL_TEXT,
    DEFAULT_HASHED_PASSWORD,
    DEFAULT_LOGIN_TEXT,
)
from src.tests.unit.user.factories import make_user
from src.tests.unit.user.fakes.fake_user_repo import FakeUserRepo
from src.user.domain.models.user import User


class PersistentUserFactory:
    def __init__(self, user_repo: FakeUserRepo) -> None:
        self._repo = user_repo

    async def create_user(
        self,
        name: str = DEFAULT_NAME_TEXT,
        login: str = DEFAULT_LOGIN_TEXT,
        email: str = DEFAULT_EMAIL_TEXT,
        hashed_password: str = DEFAULT_HASHED_PASSWORD,
    ) -> User:
        user = make_user(
            name=name, login=login, email=email, hashed_password=hashed_password
        )

        return await self._repo.create(user=user)
