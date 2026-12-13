from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.application.dto.training_day import UpdateTrainingDayCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.ports.workout_uow import IUnitOfWorkWorkoutEditor
from src.trainings.domain.models.workout import Workout
from src.trainings.domain.value_objects.day_order import DayOrder


class UpdateTrainingDay:
    def __init__(self, unit_of_work: IUnitOfWorkWorkoutEditor) -> None:
        self._uow = unit_of_work

    async def __call__(self, command: UpdateTrainingDayCommand) -> Workout:
        async with self._uow:
            workout = await self._uow.workout_repo.get(id=command.workout_id)

            if workout is None:
                raise WorkoutNotFoundError(workout_id=command.workout_id)
            workout.ensure_ownership(user_id=command.user_id)

            if command.name is None and command.day_order is None:
                return workout

            workout.update_day(
                day_id=command.day_id,
                name=EntityTitle(value=command.name) if command.name else None,
                day_order=(
                    DayOrder(value=command.day_order) if command.day_order else None
                ),
            )

            workout = await self._uow.workout_repo.save(workout=workout)
            await self._uow.commit()

            return workout
