from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.trainings.application.dto.workout import WorkoutReadDTO
from src.trainings.infrastructure.mappers.workout_mapper import WorkoutMapper
from src.trainings.infrastructure.models.trainingday import TrainingDayModel
from src.trainings.infrastructure.models.workout import WorkoutModel


class WorkoutReader:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get(self, user_id: UUID, id: int) -> WorkoutReadDTO | None:
        stmt = (
            select(WorkoutModel)
            .where(WorkoutModel.user_id == user_id, WorkoutModel.id == id)
            .options(
                selectinload(WorkoutModel.training_days).selectinload(
                    TrainingDayModel.day_exercises
                )
            )
        )

        result = await self.session.execute(stmt)
        workout = result.scalars().one_or_none()

        if workout is None:
            return workout

        return WorkoutMapper.to_dto(workout)
