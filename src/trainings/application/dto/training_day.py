from dataclasses import dataclass
from uuid import UUID

from src.trainings.application.dto.day_exercise import DayExerciseReadDTO


@dataclass(frozen=True)
class AddTrainingDayCommand:
    user_id: UUID
    workout_id: int
    name: str
    day_order: int


@dataclass(frozen=True)
class UpdateTrainingDayCommand:
    user_id: UUID
    workout_id: int
    day_id: int
    name: str | None = None
    day_order: int | None = None


@dataclass(frozen=True)
class GetTrainingDayCommand:
    user_id: UUID


@dataclass(frozen=True)
class TrainingDayReadDTO:
    id: int
    workout_id: int
    name: str
    day_order: int
    day_exercises: list[DayExerciseReadDTO]
