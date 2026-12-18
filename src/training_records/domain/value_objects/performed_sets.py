from dataclasses import dataclass


@dataclass(frozen=True)
class PerformedSet:
    set_number: int
    reps: int | None = None
    weight: float | None = None
    time_for_set_in_seconds: int | None = None
