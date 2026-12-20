from dataclasses import dataclass

from src.shared.domain.exceptions import InvalidExerciseOrderError


@dataclass(frozen=True)
class ExerciseOrder:
    value: int

    def __post_init__(self) -> None:
        if self.value < 1:
            raise InvalidExerciseOrderError()
