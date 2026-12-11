from sqlalchemy import delete
from sqlalchemy.dialects.postgresql.asyncpg import AsyncAdapt_asyncpg_dbapi
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.trainings.training_day.application.exceptions import (
    TrainingDayConcurrencyError,
    TrainingDayNotCreatedError,
    TrainingDayUniqueConstraintError,
)
from src.trainings.training_day.domain.day_exercise_model import DayExercise
from src.trainings.training_day.domain.training_day_model import TrainingDay
from src.trainings.training_day.infrastructure.mappers.training_day_mapper import (
    TrainingDayMapper,
)
from src.trainings.training_day.infrastructure.models.dayexercise import (
    DayExerciseModel,
)
from src.trainings.training_day.infrastructure.models.trainingday import (
    TrainingDayModel,
)


class TrainingDayRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def _get_model(self, id: int) -> TrainingDayModel | None:
        training_day_model = await self.session.get(
            TrainingDayModel, id, options=[selectinload(TrainingDayModel.day_exercises)]
        )
        return training_day_model

    async def get(self, id: int) -> TrainingDay | None:
        training_day_model = await self._get_model(id)

        if training_day_model is None:
            return None

        return TrainingDayMapper.to_domain(training_day_model)

    async def create(self, training_day: TrainingDay) -> TrainingDay:
        training_day_model = TrainingDayMapper.to_orm(training_day)

        self.session.add(training_day_model)

        try:
            await self.session.flush()
        except IntegrityError as err:
            if isinstance(err.orig, AsyncAdapt_asyncpg_dbapi.UniqueViolationError):
                raise TrainingDayUniqueConstraintError() from err
            raise

        return TrainingDayMapper.to_domain(training_day_model)

    @staticmethod
    def _save_exercise(
        day_exercises_model: DayExerciseModel, day_exercises: DayExercise
    ) -> DayExerciseModel:
        day_exercises_model.exercise_order = day_exercises.exercise_order.value

        return day_exercises_model

    def _save_exercises(
        self,
        day_exercises_model: list[DayExerciseModel],
        day_exercises: list[DayExercise],
    ) -> list[DayExerciseModel]:
        existing_exercises = {e.exercise_id: e for e in day_exercises_model}

        updated_exercises = [
            (
                self._save_exercise(existing_exercises[e.exercise_id], e)
                if e.exercise_id in existing_exercises
                else TrainingDayMapper.to_orm_day_exercise(e)
            )
            for e in day_exercises
        ]

        return updated_exercises

    async def save(self, training_day: TrainingDay) -> TrainingDay:
        if training_day.id is None:
            raise TrainingDayNotCreatedError()

        training_day_model = await self._get_model(training_day.id)

        if training_day_model is None:
            raise TrainingDayConcurrencyError(training_day.id)

        training_day_model.name = training_day.name.value
        training_day_model.day_order = training_day.day_order.value
        training_day_model.day_exercises = self._save_exercises(
            training_day_model.day_exercises, training_day.day_exercises
        )

        try:
            await self.session.flush()
        except IntegrityError as err:
            if isinstance(err.orig, AsyncAdapt_asyncpg_dbapi.UniqueViolationError):
                raise TrainingDayUniqueConstraintError() from err
            raise

        return TrainingDayMapper.to_domain(training_day_model)

    async def delete(self, id: int) -> None:
        stmt = delete(TrainingDayModel).where(TrainingDayModel.id == id)

        await self.session.execute(stmt)
        await self.session.flush()
