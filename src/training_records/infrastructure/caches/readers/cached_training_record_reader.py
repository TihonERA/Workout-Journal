from datetime import datetime
from uuid import UUID

from src.training_records.application.dto import ExerciseRecordRead, TrainingRecordRead
from src.training_records.infrastructure.caches.ports import ITrainingRecordCache
from src.training_records.infrastructure.ports import ITrainingRecordReader


class CachedTrainingRecordReader:
    def __init__(
        self,
        training_record_reader: ITrainingRecordReader,
        training_record_cache: ITrainingRecordCache,
    ) -> None:
        self._reader = training_record_reader
        self._cache = training_record_cache

    async def get_by_id(self, user_id: UUID, id: UUID) -> TrainingRecordRead | None:
        if training_record := await self._cache.get_by_id(user_id=user_id, id=id):
            return training_record

        training_record = await self._reader.get_by_id(user_id=user_id, id=id)

        if training_record is None:
            return training_record

        await self._cache.set_training_record(training_record=training_record)

        return training_record

    async def get_training_records(
        self,
        user_id: UUID,
        workout_id: int | None,
        day_id: int | None,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[TrainingRecordRead]:
        training_records = await self._cache.get_training_records(
            user_id=user_id,
            workout_id=workout_id,
            day_id=day_id,
            created_from=created_from,
            created_to=created_to,
            page=page,
        )

        if training_records is not None:
            return training_records

        training_records = await self._reader.get_training_records(
            user_id=user_id,
            workout_id=workout_id,
            day_id=day_id,
            created_from=created_from,
            created_to=created_to,
            page=page,
        )

        await self._cache.set_training_records(
            user_id=user_id,
            workout_id=workout_id,
            day_id=day_id,
            created_from=created_from,
            created_to=created_to,
            page=page,
            training_records=training_records,
        )

        return training_records

    async def get_exercise_records(
        self,
        user_id: UUID,
        exercise_id: int,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[ExerciseRecordRead]:
        exercise_records = await self._cache.get_exercise_records(
            user_id=user_id,
            exercise_id=exercise_id,
            created_from=created_from,
            created_to=created_to,
            page=page,
        )

        if exercise_records is not None:
            return exercise_records

        exercise_records = await self._reader.get_exercise_records(
            user_id=user_id,
            exercise_id=exercise_id,
            created_from=created_from,
            created_to=created_to,
            page=page,
        )

        await self._cache.set_exercise_records(
            user_id=user_id,
            exercise_id=exercise_id,
            created_from=created_from,
            created_to=created_to,
            page=page,
            exercise_records=exercise_records,
        )

        return exercise_records
