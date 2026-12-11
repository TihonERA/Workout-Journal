from src.trainings.training_day.application.dto import UpdateDayExerciseCommand
from src.trainings.training_day.application.ports import (
    IUnitOfWorkTrainingDay,
)
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayNotFound,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay


class UpdateDayExerciseUseCase:
    def __init__(
        self,
        unit_of_work: IUnitOfWorkTrainingDay,
    ):
        self._uow = unit_of_work

    async def __call__(self, command: UpdateDayExerciseCommand) -> TrainingDay:
        async with self._uow:
            training_day = await self._uow.tr_day_repo.get(id=command.day_id)

            if training_day is None:
                raise TrainingDayNotFound(day_id=command.day_id)

            training_day.ensure_belongs_to_workout(workout_id=command.workout_id)
            training_day.update_exercise(
                exercise_id=command.exercise_id, exercise_order=command.exercise_order
            )

            training_day = await self._uow.tr_day_repo.save(training_day=training_day)

            await self._uow.commit()

            return training_day
