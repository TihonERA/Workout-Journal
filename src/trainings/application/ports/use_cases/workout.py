from typing import Protocol
from uuid import UUID

from src.trainings.application.dto.workout import (
    CreateWorkoutCommand,
    UpdateWorkoutCommand,
    WorkoutReadDTO,
)
from src.trainings.domain.models.workout import Workout


class ICreateWorkoutUseCase(Protocol):
    async def __call__(self, command: CreateWorkoutCommand) -> Workout: ...


class IDeleteWorkoutUseCase(Protocol):
    async def __call__(self, user_id: UUID, workout_id: int) -> None: ...


class IGetWorkout(Protocol):
    async def __call__(self, user_id: UUID, workout_id: int) -> WorkoutReadDTO: ...


class IUpdateWorkoutUseCase(Protocol):
    async def __call__(self, command: UpdateWorkoutCommand) -> Workout: ...
