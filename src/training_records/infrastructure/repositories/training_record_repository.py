from uuid import UUID

from sqlalchemy import delete
from sqlalchemy.ext.asyncio import AsyncSession

from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.infrastructure.mappers.training_record_mapper import (
    TrainingRecordMapper,
)
from src.training_records.infrastructure.models.training_record import (
    TrainingRecordModel,
)


class TrainingRecordRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, training_record: TrainingRecord) -> None:
        training_record_model = TrainingRecordMapper.to_orm(
            training_record=training_record
        )

        self._session.add(training_record_model)
        await self._session.flush()

    async def delete(self, user_id: UUID, id: UUID) -> bool:
        stmt = (
            delete(TrainingRecordModel)
            .where(TrainingRecordModel.id == id, TrainingRecordModel.user_id == user_id)
            .returning(TrainingRecordModel.id)
        )

        result = await self._session.execute(stmt)
        training_record_id = result.scalar_one_or_none()
        await self._session.flush()

        return training_record_id is not None
