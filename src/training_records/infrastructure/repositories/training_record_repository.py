from uuid import UUID

from sqlalchemy import delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.infrastructure.mappers.training_record_mapper import (
    TrainingRecordMapper,
)
from src.training_records.infrastructure.models.exercise_record import (
    ExerciseRecordModel,
)
from src.training_records.infrastructure.models.training_record import (
    TrainingRecordModel,
)


class TrainingRecordRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: UUID) -> TrainingRecord | None:
        training_record_model = await self._session.get(
            TrainingRecordModel,
            id,
            with_for_update=True,
            options=[
                selectinload(TrainingRecordModel.exercise_records).selectinload(
                    ExerciseRecordModel.set_records
                )
            ],
        )

        if training_record_model is None:
            return None

        return TrainingRecordMapper.to_domain(
            training_record_model=training_record_model
        )

    async def create(self, training_record: TrainingRecord) -> None:
        training_record_model = TrainingRecordMapper.to_orm(
            training_record=training_record
        )

        self._session.add(training_record_model)
        await self._session.flush()

    async def delete(self, id: UUID) -> None:
        stmt = delete(TrainingRecordModel).where(TrainingRecordModel.id == id)

        await self._session.execute(stmt)
        await self._session.flush()
