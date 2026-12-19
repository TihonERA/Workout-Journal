from datetime import datetime, timedelta, timezone
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp

DEFAULT_ID = UUID("00000000-0000-0000-0000-000000000001")
DEFAULT_USER_ID = UUID("00000000-0000-0000-0000-000000000002")
DEFAULT_NAME_TEXT = "record"
DEFAULT_STARTED_AT = datetime(2026, 12, 19, 19, 22, tzinfo=timezone.utc)
DEFAULT_FINISHED_AT = DEFAULT_STARTED_AT + timedelta(minutes=10)

DEFAULT_EXERCISE_ID = 1
DEFAULT_EXERCISE_ORDER = 1
DEFAULT_SET_NUMBER = 1
DEFAULT_REPS = 10
DEFAULT_WEIGHT = 30.0
DEFAULT_TIME_FOR_SET_IN_SECONDS = 70

DEFAULT_TIME_PERIOD = TimePeriod(
    started_at=TimeStamp(DEFAULT_STARTED_AT),
    finished_at=TimeStamp(DEFAULT_FINISHED_AT),
)
DEFAULT_TITLE = EntityTitle(value=DEFAULT_NAME_TEXT)
