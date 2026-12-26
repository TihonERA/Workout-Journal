from typing import Protocol
from uuid import UUID

from src.user.application.exceptions import UserNotFoundError
from src.user.domain.models.user import User


class IUserReader(Protocol):
    async def get_by_id(self, id: UUID) -> User | None: ...


class GetUser:
    def __init__(self, user_reader: IUserReader) -> None:
        self._reader = user_reader

    async def __call__(self, id: UUID) -> User:
        user = await self._reader.get_by_id(id=id)

        if user is None:
            raise UserNotFoundError(id=id)

        return user
