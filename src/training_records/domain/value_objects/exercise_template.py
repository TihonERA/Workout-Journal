from dataclasses import dataclass


@dataclass(frozen=True)
class ExerciseTemplate:
    exercise_id: int
