from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class BaseDayExerciseCommand:
    user_id: UUID
    workout_id: int
    day_id: int
    exercise_id: int
    exercise_order: int


@dataclass(frozen=True)
class AddDayExerciseCommand(BaseDayExerciseCommand): ...


@dataclass(frozen=True)
class UpdateDayExerciseCommand(BaseDayExerciseCommand): ...


@dataclass(frozen=True)
class DeleteDayExerciseCommand:
    user_id: UUID
    workout_id: int
    day_id: int
    exercise_id: int


@dataclass(frozen=True)
class DayExerciseReadDTO:
    day_id: int
    exercise_id: int
    exercise_order: int
