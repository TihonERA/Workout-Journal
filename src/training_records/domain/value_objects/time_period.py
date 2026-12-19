from dataclasses import dataclass
from datetime import timedelta
from typing import ClassVar

from src.training_records.domain.exceptions.time_period import InvalidTimePeriodError
from src.training_records.domain.value_objects.time_stamp import TimeStamp


@dataclass(frozen=True)
class TimePeriod:
    started_at: TimeStamp
    finished_at: TimeStamp

    MIN_DURATION: ClassVar[timedelta] = timedelta(0)
    MAX_DURATION: ClassVar[timedelta] = timedelta(hours=8)

    def __post_init__(self) -> None:
        duration = self.finished_at.value - self.started_at.value
        if not (self.MIN_DURATION <= duration <= self.MAX_DURATION):
            raise InvalidTimePeriodError()
