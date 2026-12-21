from dataclasses import dataclass

from src.training_records.domain.exceptions.reps import InvalidRepsError


@dataclass(frozen=True)
class Reps:
    value: int

    def __post_init__(self) -> None:
        if self.value < 1:
            raise InvalidRepsError()
