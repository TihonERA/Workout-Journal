from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.performed_sets import PerformedSet


def make_performed_set(
    set_number=1, reps=10, weight=30, time_for_set_in_seconds=70
) -> PerformedSet:
    return PerformedSet(
        set_number=set_number,
        reps=reps,
        weight=weight,
        time_for_set_in_seconds=time_for_set_in_seconds,
    )


def make_performed_exercise(
    exercise_id=1, exercise_order=1, sets: list[PerformedSet] | None = None
) -> PerformedExercise:
    return PerformedExercise(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=sets or []
    )
