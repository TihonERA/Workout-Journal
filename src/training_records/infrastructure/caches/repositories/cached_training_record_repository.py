from uuid import UUID

from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.infrastructure.caches.ports import ITrainingRecordCache
from src.training_records.infrastructure.ports import ITrainingRecordRepository


class CachedTrainingRecordRepository:
    def __init__(
        self,
        training_record_repo: ITrainingRecordRepository,
        training_record_cache: ITrainingRecordCache,
    ) -> None:
        self._repo = training_record_repo
        self._cache = training_record_cache

    async def create(self, training_record: TrainingRecord) -> None:
        await self._repo.create(training_record=training_record)

        await self._cache.delete_training_record(
            user_id=training_record.user_id, id=training_record.id
        )
        await self._cache.delete_user_records(user_id=training_record.user_id)

    async def delete(self, user_id: UUID, id: UUID) -> bool:
        result = await self._repo.delete(user_id=user_id, id=id)

        if result:
            await self._cache.delete_training_record(user_id=user_id, id=id)
            await self._cache.delete_user_records(user_id=user_id)

        return result
