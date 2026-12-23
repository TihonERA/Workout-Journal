from datetime import datetime
from typing import Final
from uuid import UUID

from redis.asyncio import Redis

from src.training_records.application.dto import ExerciseRecordRead, TrainingRecordRead
from src.training_records.infrastructure.caches.serializers.exercise_record_cache_serializer import (
    ExerciseRecordCacheSerializer,
)
from src.training_records.infrastructure.caches.serializers.training_record_cache_serializer import (
    TrainingRecordCacheSerializer,
)


class TrainingRecordCache:
    _PREFIX: Final = "tr_record:"
    _TTL: Final = 24 * 3600

    def __init__(self, cache_client: Redis) -> None:
        self._cache = cache_client

    @classmethod
    def _formate_get_by_id_key(cls, user_id: UUID, id: UUID) -> str:
        return cls._PREFIX + f"{user_id}:{id}"

    async def get_by_id(self, user_id: UUID, id: UUID) -> TrainingRecordRead | None:
        key = self._formate_get_by_id_key(user_id=user_id, id=id)

        if training_record_json := await self._cache.get(key):
            return TrainingRecordCacheSerializer.to_training_record(
                training_record_json=training_record_json
            )

        return None

    @classmethod
    def _formate_get_training_records_key(
        cls,
        user_id: UUID,
        workout_id: int | None,
        day_id: int | None,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> str:
        return (
            cls._PREFIX
            + f"{user_id}:{workout_id}:{day_id}:{created_from}:{created_to}:{page}"
        )

    async def get_training_records(
        self,
        user_id: UUID,
        workout_id: int | None,
        day_id: int | None,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[TrainingRecordRead] | None:
        key = self._formate_get_training_records_key(
            user_id=user_id,
            workout_id=workout_id,
            day_id=day_id,
            created_from=created_from,
            created_to=created_to,
            page=page,
        )

        if training_records_json := await self._cache.get(key):
            return TrainingRecordCacheSerializer.to_training_records(
                training_records_json=training_records_json
            )

        return None

    async def get_exercise_records(
        self,
        user_id: UUID,
        exercise_id: int,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[ExerciseRecordRead] | None:
        key = (
            self._PREFIX + f"{user_id}:{exercise_id}:{created_from}:{created_to}:{page}"
        )

        if exercise_records_json := await self._cache.get(key):
            return ExerciseRecordCacheSerializer.to_exercise_records(
                exercise_records_json=exercise_records_json
            )

        return None

    async def set_training_record(self, training_record: TrainingRecordRead) -> None:
        key = self._formate_get_by_id_key(
            user_id=training_record.user_id, id=training_record.id
        )

        training_record_json = TrainingRecordCacheSerializer.to_json(
            training_record=training_record
        )
        await self._cache.set(name=key, value=training_record_json, ex=self._TTL)
