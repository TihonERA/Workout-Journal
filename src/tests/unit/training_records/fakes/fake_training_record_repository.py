from copy import deepcopy
from uuid import UUID

from src.training_records.domain.models.training_record import TrainingRecord


class FakeTrainingRecordRepository:
    def __init__(self) -> None:
        self._storage: dict[UUID, TrainingRecord] = {}

    async def create(self, training_record: TrainingRecord) -> None:
        self._storage[training_record.id] = deepcopy(training_record)
