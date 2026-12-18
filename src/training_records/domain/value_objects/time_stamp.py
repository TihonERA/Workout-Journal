from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class TimeStamp:
    value: datetime

    def __post_init__(self) -> None:
        if self.value.tzinfo is None:
            raise
        object.__setattr__(self, "value", self.value.astimezone(timezone.utc))
