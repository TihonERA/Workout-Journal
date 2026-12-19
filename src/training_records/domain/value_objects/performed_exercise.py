from dataclasses import dataclass

from src.training_records.domain.value_objects.performed_sets import PerformedSet


@dataclass(frozen=True)
class PerformedExercise:
    exercise_id: int
    exercise_order: int
    sets: list[PerformedSet]
