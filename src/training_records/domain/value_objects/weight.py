from dataclasses import dataclass

from src.training_records.domain.exceptions.weight import InvalidWeightError


@dataclass(frozen=True)
class Weight:
    value: float

    def __post_init__(self) -> None:
        if self.value < 0:
            raise InvalidWeightError()
