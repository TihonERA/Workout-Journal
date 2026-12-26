from typing import Protocol
from uuid import UUID

from src.user.domain.models.user import User
from src.user.infrastructure.ports import IUserRepo


class IUserCacheDeletor(Protocol):
    async def delete_user(self, id: UUID) -> None: ...


class CachedUserRepo:
    def __init__(self, user_repo: IUserRepo, user_cache: IUserCacheDeletor) -> None:
        self._repo = user_repo
        self._cache = user_cache

    async def get_by_id(self, id: UUID) -> User | None:
        return await self._repo.get_by_id(id=id)

    async def create(self, user: User) -> User:
        return await self._repo.create(user=user)

    async def save(self, user: User) -> None:
        await self._repo.save(user=user)

        if user.id is not None:
            await self._cache.delete_user(id=user.id)

    async def delete(self, id: UUID) -> None:
        await self._repo.delete(id=id)
        await self._cache.delete_user(id=id)
