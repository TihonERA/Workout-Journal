from datetime import datetime
from typing import Final
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.training_records.application.dto import ExerciseRecordRead, TrainingRecordRead
from src.training_records.infrastructure.mappers.exercise_record_mapper import (
    ExerciseRecordMapper,
)
from src.training_records.infrastructure.mappers.training_record_mapper import (
    TrainingRecordMapper,
)
from src.training_records.infrastructure.models.exercise_record import (
    ExerciseRecordModel,
)
from src.training_records.infrastructure.models.training_record import (
    TrainingRecordModel,
)


class TrainingRecordReader:
    PAGE_SIZE: Final = 32

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, user_id: UUID, id: UUID) -> TrainingRecordRead | None:
        stmt = (
            select(TrainingRecordModel)
            .where(TrainingRecordModel.id == id, TrainingRecordModel.user_id == user_id)
            .options(
                selectinload(TrainingRecordModel.exercise_records).selectinload(
                    ExerciseRecordModel.set_records
                )
            )
        )

        result = await self._session.execute(stmt)
        training_record_model = result.scalar_one_or_none()

        if training_record_model is None:
            return None

        return TrainingRecordMapper.to_read(training_record_model=training_record_model)

    def _calc_offset(self, page_count: int) -> int:
        return (page_count - 1) * self.PAGE_SIZE

    async def get_training_records(
        self,
        user_id: UUID,
        workout_id: int | None,
        day_id: int | None,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[TrainingRecordRead]:
        stmt = select(TrainingRecordModel).where(TrainingRecordModel.user_id == user_id)

        if workout_id is not None:
            stmt = stmt.where(TrainingRecordModel.workout_id == workout_id)

        if day_id is not None:
            stmt = stmt.where(TrainingRecordModel.day_id == day_id)

        if created_from is not None:
            stmt = stmt.where(TrainingRecordModel.created_at >= created_from)

        if created_to is not None:
            stmt = stmt.where(TrainingRecordModel.created_at <= created_to)

        offset = self._calc_offset(page_count=page)

        stmt = (
            stmt.order_by(TrainingRecordModel.created_at.desc())
            .offset(offset)
            .limit(self.PAGE_SIZE)
        )

        result = await self._session.execute(stmt)
        training_record_models = result.scalars().all()

        return [TrainingRecordMapper.to_read(t) for t in training_record_models]

    async def get_exercise_records(
        self,
        user_id: UUID,
        exercise_id: int,
        created_from: datetime | None,
        created_to: datetime | None,
        page: int,
    ) -> list[ExerciseRecordRead]:
        stmt = (
            select(ExerciseRecordModel)
            .join(TrainingRecordModel)
            .where(
                TrainingRecordModel.user_id == user_id,
                ExerciseRecordModel.exercise_id == exercise_id,
            )
        )

        if created_from is not None:
            stmt = stmt.where(TrainingRecordModel.created_at >= created_from)

        if created_to is not None:
            stmt = stmt.where(TrainingRecordModel.created_at <= created_to)

        offset = self._calc_offset(page_count=page)

        stmt = (
            stmt.order_by(TrainingRecordModel.created_at.desc())
            .offset(offset)
            .limit(self.PAGE_SIZE)
        )

        result = await self._session.execute(stmt)
        exercise_record_models = result.scalars().all()

        return [ExerciseRecordMapper.to_read(e) for e in exercise_record_models]
