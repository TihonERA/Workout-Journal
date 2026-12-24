from uuid import UUID

from src.tests.unit.training_records.constants import (
    DEFAULT_ID,
    DEFAULT_NAME_TEXT,
    DEFAULT_USER_ID,
)
from src.tests.unit.training_records.infrastructure.caches.readers.test_cached_training_record.constants import (
    DEFAULT_TIME_PERIOD_READ,
)
from src.training_records.application.dto import (
    ExerciseRecordRead,
    PeriodRead,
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
