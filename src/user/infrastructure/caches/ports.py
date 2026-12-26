from typing import Protocol
from uuid import UUID

from src.user.application.dto import UserRead


class IUserCache(Protocol):
    async def get_by_id(self, id: UUID) -> UserRead | None: ...
    async def delete_user(self, id: UUID) -> None: ...
    async def set_user(self, user: UserRead) -> None: ...
