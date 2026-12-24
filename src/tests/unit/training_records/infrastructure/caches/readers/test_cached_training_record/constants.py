from src.tests.unit.training_records.constants import (
    DEFAULT_FINISHED_AT,
    DEFAULT_STARTED_AT,
)
from src.training_records.application.dto import PeriodRead

DEFAULT_TIME_PERIOD_READ = PeriodRead(
    started_at=DEFAULT_STARTED_AT, finished_at=DEFAULT_FINISHED_AT
)
