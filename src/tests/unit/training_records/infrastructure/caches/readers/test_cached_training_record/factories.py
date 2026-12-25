from uuid import UUID

from src.tests.unit.constants import DEFAULT_NAME_TEXT
from src.tests.unit.training_records.constants import (
    DEFAULT_EXERCISE_ID,
    DEFAULT_EXERCISE_ORDER,
    DEFAULT_ID,
    DEFAULT_USER_ID,
)
from src.tests.unit.training_records.infrastructure.caches.readers.test_cached_training_record.constants import (
    DEFAULT_TIME_PERIOD_READ,
)
from src.training_records.application.dto import (
    ExerciseRecordRead,
    PeriodRead,
    SetRecordRead,
    TrainingRecordRead,
    WorkoutReferenceRead,
)


def make_training_record_read(
    id: UUID = DEFAULT_ID,
    user_id: UUID = DEFAULT_USER_ID,
    workout_reference: WorkoutReferenceRead | None = None,
    name: str = DEFAULT_NAME_TEXT,
    period: PeriodRead = DEFAULT_TIME_PERIOD_READ,
    exercise_records: list[ExerciseRecordRead] | None = None,
) -> TrainingRecordRead:
    return TrainingRecordRead(
        id=id,
        user_id=user_id,
        workout_reference=workout_reference,
        name=name,
        period=period,
        exercise_records=exercise_records or [],
    )


def make_exercise_record_read(
    exercise_id: int = DEFAULT_EXERCISE_ID,
    exercise_order: int = DEFAULT_EXERCISE_ORDER,
    sets: list[SetRecordRead] | None = None,
) -> ExerciseRecordRead:
    return ExerciseRecordRead(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=sets or []
    )
