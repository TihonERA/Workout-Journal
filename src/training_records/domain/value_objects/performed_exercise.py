from dataclasses import dataclass


@dataclass(frozen=True)
class PerformedExercise:
    exercise_id: int
    exercise_name: str
    sets: list
