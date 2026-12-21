from dataclasses import dataclass

from src.shared.domain.value_objects.exercise_order import ExerciseOrder
from src.training_records.domain.exceptions.exercise_record import (
    SetNumberUniquenessError,
)
from src.training_records.domain.models.set_record import SetRecord


@dataclass
class ExerciseRecord:
    exercise_id: int | None
    exercise_order: ExerciseOrder
    sets: list[SetRecord]

    def __post_init__(self) -> None:
        seen = set()

        for set_ in self.sets:
            if set_.set_number.value in seen:
                raise SetNumberUniquenessError(set_number=set_.set_number.value)
            seen.add(set_.set_number.value)
