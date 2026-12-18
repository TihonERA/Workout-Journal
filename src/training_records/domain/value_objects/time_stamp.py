from dataclasses import dataclass
from datetime import datetime, timezone

from src.training_records.domain.exceptions.time_stamp import MissingTimeZoneError


@dataclass(frozen=True)
class TimeStamp:
    value: datetime

    def __post_init__(self) -> None:
        if self.value.tzinfo is None:
            raise MissingTimeZoneError()
        object.__setattr__(self, "value", self.value.astimezone(timezone.utc))
