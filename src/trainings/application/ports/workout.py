from typing import Protocol
from uuid import UUID

from src.trainings.application.dto.workout import (
    WorkoutReadDTO,
)
from src.trainings.domain.models.workout import Workout


class IWorkoutReader(Protocol):
    async def get(self, user_id: UUID, id: int) -> WorkoutReadDTO | None: ...


class IWorkoutEditor(Protocol):
    async def get(self, id: int) -> Workout | None: ...
    async def save(self, workout: Workout) -> Workout: ...
