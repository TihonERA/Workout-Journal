from uuid import UUID

from redis.asyncio import Redis

from src.user.application.dto import UserRead
from src.user.infrastructure.caches.serializers.user_cache_serializer import (
    UserCacheSerializer,
)


class UserCache:
    _PREFIX = "user:"
    _DEFAULT_TTL = 3600 * 24

    def __init__(self, cache_client: Redis) -> None:
        self._cache = cache_client

    @classmethod
    def _formate_get_by_id_key(cls, id: UUID) -> str:
        return cls._PREFIX + f"{id}"

    async def get_by_id(self, id: UUID) -> UserRead | None:
        key = self._formate_get_by_id_key(id=id)

        if user_json := await self._cache.get(key):
            return UserCacheSerializer.to_user(json=user_json)

    async def set_user(self, user: UserRead) -> None:
        key = self._formate_get_by_id_key(id=user.id)

        user_json = UserCacheSerializer.to_json(user=user)

        await self._cache.set(name=key, value=user_json, ex=self._DEFAULT_TTL)

    async def delete_user(self, id: UUID) -> None:
        key = self._formate_get_by_id_key(id=id)

        await self._cache.delete(key)
