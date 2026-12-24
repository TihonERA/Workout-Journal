from copy import deepcopy
from uuid import UUID

from src.training_records.domain.models.training_record import TrainingRecord


class FakeTrainingRecordRepository:
    def __init__(self) -> None:
        self._storage: dict[UUID, TrainingRecord] = {}

    async def get_by_id(self, id: UUID) -> TrainingRecord | None:
        return deepcopy(self._storage.get(id))

    async def create(self, training_record: TrainingRecord) -> None:
        self._storage[training_record.id] = deepcopy(training_record)

    async def delete(self, user_id: UUID, id: UUID) -> bool:
        result = self._storage.pop(id, None)
        return result is not None
