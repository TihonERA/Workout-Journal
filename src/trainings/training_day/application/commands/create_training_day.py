from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.training_day.application.dto import CreateTrainingDayCommand
from src.trainings.training_day.application.exceptions import (
    TrainingDayOrderConflictError,
    TrainingDayUniqueConstraintError,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay
from src.trainings.training_day.domain.value_objects.day_order import DayOrder


class TrainingDayCreator(Protocol):
    async def create(self, training_day: TrainingDay) -> TrainingDay: ...


class IUnitOfWorkTrainingDayCreator(IUnitOfWork, Protocol):
    @property
    def tr_day_repo(self) -> TrainingDayCreator: ...


class CreateTrainingDayUseCase:
    def __init__(
        self,
        unit_of_work: IUnitOfWorkTrainingDayCreator,
    ) -> None:
        self._uow = unit_of_work

    async def __call__(self, command: CreateTrainingDayCommand) -> TrainingDay:
        training_day = TrainingDay.create(
            workout_id=command.workout_id,
            name=EntityTitle(command.name),
            day_order=DayOrder(command.day_order),
        )

        async with self._uow:
            try:
                training_day = await self._uow.tr_day_repo.create(training_day)
            except TrainingDayUniqueConstraintError as err:
                raise TrainingDayOrderConflictError(
                    day_order=command.day_order
                ) from err

            await self._uow.commit()

            return training_day
