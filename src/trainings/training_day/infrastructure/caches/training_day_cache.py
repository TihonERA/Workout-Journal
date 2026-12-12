from typing import Final

from redis.asyncio import Redis

from src.shared.infrastructure.caches.error_handler import handle_redis_error
from src.trainings.training_day.application.dto import TrainingDayReadDTO
from src.trainings.training_day.infrastructure.caches.serializers.training_cache_serializer import (
    TrainingDayCacheSerializer,
)


class TrainingDayCache:
    PREFIX: Final = "training_day:"
    TTL: Final = 24 * 3600

    def __init__(self, redis: Redis) -> None:
        self._redis = redis

    def _generate_key(self, id: int) -> str:
        return f"{self.PREFIX}{id}"

    @handle_redis_error
    async def get(self, id: int) -> TrainingDayReadDTO | None:
        key = self._generate_key(id=id)

        if training_day_json := await self._redis.get(name=key):
            return TrainingDayCacheSerializer.from_json(
                training_day_json=training_day_json
            )

        return None

    @handle_redis_error
    async def set(self, training_day: TrainingDayReadDTO) -> None:
        key = self._generate_key(id=training_day.id)

        training_day_json = TrainingDayCacheSerializer.to_json(
            training_day=training_day
        )

        await self._redis.set(name=key, value=training_day_json, ex=self.TTL)

    @handle_redis_error
    async def delete(self, id: int) -> None:
        key = self._generate_key(id=id)

        await self._redis.delete(key)
