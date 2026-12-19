from datetime import datetime, timedelta, timezone

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp

DEFAULT_NAME = EntityTitle(value="record")
DEFAULT_START = datetime(
    year=2026, month=12, day=19, hour=13, minute=51, tzinfo=timezone.utc
)
DEFAULT_TIME_PERIOD = TimePeriod(
    started_at=TimeStamp(DEFAULT_START),
    finished_at=TimeStamp(DEFAULT_START + timedelta(minutes=10)),
)
