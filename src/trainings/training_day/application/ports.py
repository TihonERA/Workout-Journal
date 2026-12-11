from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.trainings.training_day.application.dto import (
    CreateDayExerciseCommand,
    CreateTrainingDayCommand,
    TrainingDayReadDTO,
    UpdateDayExerciseCommand,
    UpdateTrainingDayCommand,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay


class TrainingDayRepositoryPort(Protocol):
    async def get(self, id: int) -> TrainingDay | None: ...
    async def save(self, training_day: TrainingDay) -> TrainingDay: ...


class ITrainingDayReader(Protocol):
    async def get(self, id: int) -> TrainingDayReadDTO | None: ...


class IUnitOfWorkTrainingDay(IUnitOfWork, Protocol):
    @property
    def tr_day_repo(self) -> TrainingDayRepositoryPort: ...


class ICreateTrainingDayUseCase(Protocol):
    async def __call__(self, command: CreateTrainingDayCommand) -> TrainingDay: ...


class IGetTrainingDayUseCase(Protocol):
    async def __call__(self, day_id: int) -> TrainingDayReadDTO: ...


class IUpdateTrainingDayUseCase(Protocol):
    async def __call__(self, command: UpdateTrainingDayCommand) -> TrainingDay: ...


class IDeleteTrainingDayUseCase(Protocol):
    async def __call__(self, workout_id: int, day_id: int) -> None: ...


class ICreateDayExerciseUseCase(Protocol):
    async def __call__(self, command: CreateDayExerciseCommand) -> TrainingDay: ...


class IUpdateDayExerciseUseCase(Protocol):
    async def __call__(self, command: UpdateDayExerciseCommand) -> TrainingDay: ...


class IDeleteDayExerciseUseCase(Protocol):
    async def __call__(
        self, workout_id: int, day_id: int, exercise_id: int
    ) -> TrainingDay: ...


class ITrainingDayCache(Protocol):
    async def get(self, id: int) -> TrainingDayReadDTO | None: ...
    async def set(self, training_day: TrainingDayReadDTO) -> None: ...
    async def delete(self, id: int) -> None: ...


class ITrainingDayCacheDeleter(Protocol):
    async def delete(self, id: int) -> None: ...
