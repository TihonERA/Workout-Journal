from dataclasses import dataclass

from src.trainings.domain.exceptions.day_exercise import (
    DayExerciseOrderIntegrityError,
)


@dataclass(frozen=True)
class ExerciseOrder:
    value: int

    def __post_init__(self) -> None:
        if self.value < 1:
            raise DayExerciseOrderIntegrityError(exercise_order=self.value)
