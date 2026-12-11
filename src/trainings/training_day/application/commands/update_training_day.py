from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.training_day.application.dto import UpdateTrainingDayCommand
from src.trainings.training_day.application.exceptions import (
    TrainingDayOrderConflictError,
    TrainingDayUniqueConstraintError,
)
from src.trainings.training_day.application.ports import IUnitOfWorkTrainingDay
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayNotFound,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay
from src.trainings.training_day.domain.value_objects.day_order import DayOrder


class UpdateTrainingDay:
    def __init__(self, unit_of_work: IUnitOfWorkTrainingDay) -> None:
        self._uow = unit_of_work

    async def __call__(self, command: UpdateTrainingDayCommand) -> TrainingDay:
        async with self._uow:
            training_day = await self._uow.tr_day_repo.get(command.day_id)

            if training_day is None:
                raise TrainingDayNotFound(command.day_id)

            training_day.ensure_belongs_to_workout(command.workout_id)

            if command.name is None and command.day_order is None:
                return training_day

            training_day.update(
                EntityTitle(command.name) if command.name else None,
                DayOrder(command.day_order) if command.day_order else None,
            )

            try:
                training_day = await self._uow.tr_day_repo.save(training_day)
            except TrainingDayUniqueConstraintError as err:
                raise TrainingDayOrderConflictError(
                    day_order=training_day.day_order.value
                ) from err

            await self._uow.commit()

            return training_day
