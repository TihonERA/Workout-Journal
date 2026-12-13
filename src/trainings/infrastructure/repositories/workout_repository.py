from sqlalchemy import delete
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from src.trainings.application.exceptions.workout import (
    WorkoutConcurrencyError,
    WorkoutNotCreatedError,
)
from src.trainings.domain.models.day_exercise import DayExercise
from src.trainings.domain.models.training_day import TrainingDay
from src.trainings.domain.models.workout import Workout
from src.trainings.infrastructure.mappers.day_exercisse_mapper import DayExerciseMapper
from src.trainings.infrastructure.mappers.training_day_mapper import TrainingDayMapper
from src.trainings.infrastructure.mappers.workout_mapper import WorkoutMapper
from src.trainings.infrastructure.models.dayexercise import DayExerciseModel
from src.trainings.infrastructure.models.trainingday import TrainingDayModel
from src.trainings.infrastructure.models.workout import WorkoutModel


class WorkoutRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def _get_model(self, id: int) -> WorkoutModel | None:
        return await self.session.get(
            WorkoutModel,
            id,
            with_for_update=True,
            options=[
                selectinload(WorkoutModel.training_days).selectinload(
                    TrainingDayModel.day_exercises
                )
            ],
        )

    async def get(self, id: int) -> Workout | None:
        workout_model = await self._get_model(id)

        if workout_model is None:
            return None

        return WorkoutMapper.to_domain(workout_model)

    async def create(self, workout: Workout) -> Workout:
        workout_model = WorkoutMapper.to_orm(workout)
        self.session.add(workout_model)
        await self.session.flush()

        return WorkoutMapper.to_domain(workout_model)

    def _sync_exercises(
        self,
        day_exercises_model: list[DayExerciseModel],
        day_exercises: list[DayExercise],
    ) -> None:
        existing_day_exercises = {
            (e.day_id, e.exercise_id): e for e in day_exercises_model
        }
        day_exercises_to_keep = {(e.day_id, e.exercise_id): e for e in day_exercises}

        for d_ex in day_exercises:
            day_exercise_key = (d_ex.day_id, d_ex.exercise_id)

            if day_exercise_key in existing_day_exercises:
                day_exercise_model = existing_day_exercises[day_exercise_key]
                day_exercise_model.exercise_order = d_ex.exercise_order.value
            else:
                day_exercise_model = DayExerciseMapper.to_orm(day_exercise=d_ex)
                day_exercises_model.append(day_exercise_model)

        for day_exercise_key, d_ex in existing_day_exercises.items():
            if day_exercise_key not in day_exercises_to_keep:
                day_exercises_model.remove(d_ex)

    def _sync_days(
        self,
        training_days_model: list[TrainingDayModel],
        training_days: list[TrainingDay],
    ) -> None:
        existing_days = {d.id: d for d in training_days_model}
        ids_to_keep = {d.id for d in training_days}

        for day in training_days:
            if day.id in existing_days:
                day_model = existing_days[day.id]
                day_model.name = day.name.value
                day_model.day_order = day.day_order.value
                self._sync_exercises(
                    day_exercises_model=day_model.day_exercises,
                    day_exercises=day.day_exercises,
                )
            else:
                day_model = TrainingDayMapper.to_orm(training_day=day)
                training_days_model.append(day_model)

        for day_id, day in existing_days.items():
            if day_id not in ids_to_keep:
                training_days_model.remove(day)

    async def save(self, workout: Workout) -> Workout:
        if workout.id is None:
            raise WorkoutNotCreatedError()

        workout_model = await self._get_model(workout.id)

        if workout_model is None:
            raise WorkoutConcurrencyError(workout.id)

        workout_model.name = workout.name.value
        workout_model.description = workout.description
        workout_model.public = workout.public
        self._sync_days(
            training_days_model=workout_model.training_days,
            training_days=workout.training_days,
        )

        await self.session.flush()

        return WorkoutMapper.to_domain(workout_model)

    async def delete(self, id: int) -> None:
        stmt = delete(WorkoutModel).where(WorkoutModel.id == id)
        await self.session.execute(stmt)
        await self.session.flush()
