from datetime import timedelta

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.training_records.constants import DEFAULT_NAME, DEFAULT_STARTED_AT
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp

DEFAULT_TITLE_NAME = EntityTitle(value=DEFAULT_NAME)
DEFAULT_TIME_PERIOD = TimePeriod(
    started_at=TimeStamp(DEFAULT_STARTED_AT),
    finished_at=TimeStamp(DEFAULT_STARTED_AT + timedelta(minutes=10)),
)
