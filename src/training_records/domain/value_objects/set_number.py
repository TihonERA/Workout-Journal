from dataclasses import dataclass

from src.training_records.domain.exceptions.set_number import InvalidSetNumber


@dataclass(frozen=True)
class SetNumber:
    value: int

    def __post_init__(self) -> None:
        if self.value < 1:
            raise InvalidSetNumber()
