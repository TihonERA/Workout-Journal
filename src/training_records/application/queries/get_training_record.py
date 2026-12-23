from typing import Protocol
from uuid import UUID

from src.training_records.application.exceptions import TrainingRecordNotFoundError
from src.training_records.domain.models.training_record import TrainingRecord


class ITrainingRecordReader(Protocol):
    async def get_by_id(self, user_id: UUID, id: UUID) -> TrainingRecord | None: ...


class GetTrainingRecord:
    def __init__(self, reader: ITrainingRecordReader) -> None:
        self._reader = reader

    async def __call__(self, user_id: UUID, id: UUID) -> TrainingRecord:
        training_record = await self._reader.get_by_id(user_id=user_id, id=id)

        if training_record is None:
            raise TrainingRecordNotFoundError(training_record_id=id)

        return training_record
