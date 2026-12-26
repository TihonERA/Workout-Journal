from copy import deepcopy
from uuid import UUID, uuid4

from src.user.application.exceptions import (
    UserConcurrentlyDeletedError,
    UserNotCreatedError,
)
from src.user.domain.models.user import User


class FakeUserRepo:
    def __init__(self) -> None:
        self._storage: dict[UUID, User] = {}

    async def get_by_id(self, id: UUID) -> User:
        user = deepcopy(self._storage.get(id))

        if user is None:
            raise UserConcurrentlyDeletedError(id=id)

        return user

    async def exists_by_login(self, login: str) -> bool:
        return any(u.login.value == login for u in self._storage.values())

    async def exists_by_email(self, email: str) -> bool:
        return any(u.email.value == email for u in self._storage.values())

    async def create(self, user: User) -> User:
        user.id = uuid4()

        self._storage[user.id] = user
        return deepcopy(user)

    async def save(self, user: User) -> User:
        if user.id is None:
            raise UserNotCreatedError()

        user_db = self._storage.get(user.id)

        if user_db is None:
            raise UserConcurrentlyDeletedError(id=user.id)

        user_db.name = user.name
        user_db.login = user.login
        user_db.email = user.email
        user_db.hashed_password = user.hashed_password

        return deepcopy(user_db)
