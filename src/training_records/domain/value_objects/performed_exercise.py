from dataclasses import dataclass


@dataclass(frozen=True)
class PerformedExercise:
    exercise_id: int
    exercise_order: int
    sets: list
