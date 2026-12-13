from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.application.dto.training_day import AddTrainingDayCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.ports.workout_uow import IUnitOfWorkWorkoutEditor
from src.trainings.domain.models.workout import Workout
from src.trainings.domain.value_objects.day_order import DayOrder


class AddTrainingDayUseCase:
    def __init__(
        self,
        unit_of_work: IUnitOfWorkWorkoutEditor,
    ) -> None:
        self._uow = unit_of_work

    async def __call__(self, command: AddTrainingDayCommand) -> Workout:
        async with self._uow:
            workout = await self._uow.workout_repo.get(id=command.workout_id)

            if workout is None:
                raise WorkoutNotFoundError(workout_id=command.workout_id)

            workout.ensure_ownership(user_id=command.user_id)

            workout.add_day(
                name=EntityTitle(value=command.name),
                day_order=DayOrder(value=command.day_order),
            )

            workout = await self._uow.workout_repo.save(workout=workout)
            await self._uow.commit()

            return workout
