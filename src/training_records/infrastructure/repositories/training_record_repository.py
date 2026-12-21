from sqlalchemy.ext.asyncio import AsyncSession

from src.training_records.domain.models.training_record import TrainingRecord


class TrainingRecordRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, training_record: TrainingRecord) -> None: ...
