from datetime import datetime

from src.tests.unit.training_records.constants import (
    DEFAULT_FINISHED_AT,
    DEFAULT_STARTED_AT,
)
from src.training_records.application.dto import PeriodRead

DEFAULT_TIME_PERIOD_READ = PeriodRead(
    started_at=DEFAULT_STARTED_AT, finished_at=DEFAULT_FINISHED_AT
)
DEFAULT_CREATED_FROM = datetime(year=2026, month=12, day=23, hour=20, minute=5)
DEFAULT_CREATED_TO = datetime(year=2026, month=12, day=24, hour=20, minute=5)
DEFAULT_PAGE = 1
DEFAULT_WORKOUT_ID = 1
DEFAULT_DAY_ID = 1
