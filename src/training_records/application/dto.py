from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass(frozen=True)
class PerformedSetInput:
    set_number: int
    reps: int | None = None
    weight: float | None = None
    time_for_set_in_seconds: int | None = None


@dataclass(frozen=True)
class PerformedExerciseInput:
    exercise_id: int
    exercise_order: int
    sets: list[PerformedSetInput]


@dataclass(frozen=True)
class CreateStandaloneTrainingRecordCommand:
    id: UUID
    user_id: UUID
    name: str
    started_at: datetime
    finished_at: datetime
    performed_exercises: list[PerformedExerciseInput]


@dataclass(frozen=True)
class WorkoutExerciseInfo:
    exercise_id: int
    exercise_order: int


@dataclass(frozen=True)
class WorkoutInfo:
    name: str
    exercises: list[WorkoutExerciseInfo]


@dataclass(frozen=True)
class CreateTrainingRecordForWorkoutCommand:
    id: UUID
    user_id: UUID
    workout_id: int
    day_id: int
    started_at: datetime
    finished_at: datetime
    performed_exercises: list[PerformedExerciseInput]


@dataclass(frozen=True)
class WorkoutReferenceRead:
    workout_id: int
    day_id: int


@dataclass(frozen=True)
class PeriodRead:
    started_at: datetime
    finished_at: datetime


@dataclass(frozen=True)
class SetRecordRead:
    set_number: int
    reps: int | None
    weight: float | None
    time_for_set_in_seconds: int | None


@dataclass(frozen=True)
class ExerciseRecordRead:
    exercise_id: int
    exercise_order: int
    sets: list[SetRecordRead]


@dataclass(frozen=True)
class TrainingRecordRead:
    id: UUID
    user_id: UUID
    workout_reference: WorkoutReferenceRead | None
    name: str
    period: PeriodRead
    exercise_records: list[ExerciseRecordRead]
