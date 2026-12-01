from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.trainings.application.dto.training_day import (
    CreateTrainingDayCommand,
    TrainingDayReadDTO,
    UpdateTrainingDayCommand,
)
from src.trainings.domain.training_day_model import TrainingDay


class TrainingDayRepositoryPort(Protocol):
    async def get(self, id: int) -> TrainingDay | None: ...
    async def save(self, training_day: TrainingDay) -> TrainingDay: ...


class IUnitOfWorkTrainingDay(IUnitOfWork, Protocol):
    @property
    def tr_day_repo(self) -> TrainingDayRepositoryPort: ...


class ICreateTrainingDayUseCase:
    async def __call__(self, command: CreateTrainingDayCommand) -> TrainingDay: ...


class IUpdateTrainingDayUseCase:
    async def __call__(self, command: UpdateTrainingDayCommand) -> TrainingDay: ...


class IDeleteTrainingDayUseCase:
    async def __call__(self, workout_id: int, day_id: int) -> None: ...


class ITrainingDayCache:
    async def get(self, id: int) -> TrainingDayReadDTO | None: ...
    async def set(self, training_day: TrainingDayReadDTO) -> None: ...
    async def delete(self, id: int) -> None: ...
