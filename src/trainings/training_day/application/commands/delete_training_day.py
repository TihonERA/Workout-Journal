from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayNotFound,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay


class TrainingDayDeleter(Protocol):
    async def get(self, id: int) -> TrainingDay | None: ...
    async def delete(self, id: int) -> None: ...


class IUnitOfWorkTrainingDayDeleter(IUnitOfWork, Protocol):
    @property
    def tr_day_repo(self) -> TrainingDayDeleter: ...


class DeleteTrainingDayUseCase:
    def __init__(self, unit_of_work: IUnitOfWorkTrainingDayDeleter) -> None:
        self._uow = unit_of_work

    async def __call__(self, workout_id: int, day_id: int) -> None:
        async with self._uow:
            training_day = await self._uow.tr_day_repo.get(day_id)

            if training_day is None:
                raise TrainingDayNotFound(day_id)

            training_day.ensure_belongs_to_workout(workout_id)

            await self._uow.tr_day_repo.delete(day_id)

            await self._uow.commit()
