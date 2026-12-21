from dataclasses import dataclass

from src.training_records.domain.exceptions.time_for_set_in_seconds import (
    InvalidTimeForSetInSeconds,
)


@dataclass(frozen=True)
class TimeForSetInSeconds:
    value: int

    def __post_init__(self) -> None:
        if self.value < 0:
            raise InvalidTimeForSetInSeconds()
