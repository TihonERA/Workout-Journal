from uuid import UUID

from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.ports.workout_uow import IUnitOfWorkWorkoutEditor
from src.trainings.domain.models.workout import Workout


class DeleteTrainingDayUseCase:
    def __init__(self, unit_of_work: IUnitOfWorkWorkoutEditor) -> None:
        self._uow = unit_of_work

    async def __call__(self, user_id: UUID, workout_id: int, day_id: int) -> Workout:
        async with self._uow:
            workout = await self._uow.workout_repo.get(id=workout_id)

            if workout is None:
                raise WorkoutNotFoundError(workout_id=workout_id)
            workout.ensure_ownership(user_id=user_id)

            workout.delete_day(day_id=day_id)

            workout = await self._uow.workout_repo.save(workout=workout)
            await self._uow.commit()

            return workout
