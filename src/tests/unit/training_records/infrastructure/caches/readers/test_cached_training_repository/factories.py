from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.constants import DEFAULT_TITLE
from src.tests.unit.training_records.constants import (
    DEFAULT_ID,
    DEFAULT_TIME_PERIOD,
    DEFAULT_USER_ID,
)
from src.training_records.domain.models.exercise_record import ExerciseRecord
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.workout_reference import WorkoutReference


def make_training_record(
    id: UUID = DEFAULT_ID,
    user_id: UUID = DEFAULT_USER_ID,
    workout_reference: WorkoutReference | None = None,
    name: EntityTitle = DEFAULT_TITLE,
    period: TimePeriod = DEFAULT_TIME_PERIOD,
    exercise_records: list[ExerciseRecord] | None = None,
) -> TrainingRecord:
    return TrainingRecord(
        id=id,
        user_id=user_id,
        workout_reference=workout_reference,
        name=name,
        period=period,
        exercise_records=exercise_records or [],
    )
