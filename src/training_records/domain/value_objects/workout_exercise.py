from dataclasses import dataclass


@dataclass(frozen=True)
class WorkoutExercise:
    exercise_id: int
    exercise_order: int
