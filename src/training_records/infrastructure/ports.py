from datetime import datetime
from typing import Protocol
from uuid import UUID

from src.training_records.application.dto import ExerciseRecordRead, TrainingRecordRead
from src.training_records.domain.models.training_record import TrainingRecord


class ITrainingRecordRepository(Protocol):
    async def get_by_id(self, id: UUID) -> TrainingRecord | None: ...
    async def create(self, training_record: TrainingRecord) -> None: ...
    async def delete(self, id: UUID) -> None: ...


class ITrainingRecordReader(Protocol):
    async def get_by_id(self, user_id: UUID, id: UUID) -> TrainingRecordRead | None: ...
    async def get_training_records(
        self,
        user_id: UUID,
        workout_id: int | None,
        day_id: int | None,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[TrainingRecordRead]: ...
    async def get_exercise_records(
        self,
        user_id: UUID,
        exercise_id: int,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[ExerciseRecordRead]: ...
