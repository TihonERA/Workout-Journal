from dataclasses import dataclass

from src.training_records.domain.exceptions.time_period import InvalidTimePeriodError
from src.training_records.domain.value_objects.time_stamp import TimeStamp


@dataclass(frozen=True)
class TimePeriod:
    started_at: TimeStamp
    finished_at: TimeStamp

    def __post_init__(self) -> None:
        if self.started_at.value > self.finished_at.value:
            raise InvalidTimePeriodError()
