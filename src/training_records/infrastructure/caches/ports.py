from datetime import datetime
from typing import Protocol
from uuid import UUID

from src.training_records.application.dto import ExerciseRecordRead, TrainingRecordRead


class ITrainingRecordCache(Protocol):
    async def get_by_id(self, user_id: UUID, id: UUID) -> TrainingRecordRead | None: ...
    async def get_training_records(
        self,
        user_id: UUID,
        workout_id: int | None,
        day_id: int | None,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[TrainingRecordRead] | None: ...
    async def get_exercise_records(
        self,
        user_id: UUID,
        exercise_id: int,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[ExerciseRecordRead] | None: ...
    async def set_training_record(
        self, training_record: TrainingRecordRead
    ) -> None: ...
    async def set_training_records(
        self,
        user_id: UUID,
        workout_id: int | None,
        day_id: int | None,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
        training_records: list[TrainingRecordRead],
    ) -> None: ...
    async def set_exercise_records(
        self,
        user_id: UUID,
        exercise_id: int,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
        exercise_records: list[ExerciseRecordRead],
    ) -> list[ExerciseRecordRead] | None: ...
    async def delete_training_record(self, user_id: UUID, id: UUID) -> None: ...
    async def delete_user_records(self, user_id: UUID) -> None: ...
