from dataclasses import dataclass

from src.trainings.training_day.domain.value_objects.exercise_order import ExerciseOrder


@dataclass
class DayExercise:
    day_id: int | None
    exercise_id: int
    exercise_order: ExerciseOrder
