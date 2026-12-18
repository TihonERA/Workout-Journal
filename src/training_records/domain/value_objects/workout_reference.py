from dataclasses import dataclass


@dataclass(frozen=True)
class WorkoutReference:
    workout_id: int
    day_id: int
