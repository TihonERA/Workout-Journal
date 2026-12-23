from uuid import UUID

from src.tests.unit.training_records.constants import (
    DEFAULT_EXERCISE_ID,
    DEFAULT_EXERCISE_ORDER,
    DEFAULT_REPS,
    DEFAULT_SET_NUMBER,
    DEFAULT_TIME_FOR_SET_IN_SECONDS,
    DEFAULT_USER_ID,
    DEFAULT_WEIGHT,
)
from src.training_records.application.dto import (
    PerformedExerciseInput,
    PerformedSetInput,
    WorkoutExerciseInfo,
)
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.performed_sets import PerformedSet


def make_performed_set(
    set_number=DEFAULT_SET_NUMBER,
    reps=DEFAULT_REPS,
    weight=DEFAULT_WEIGHT,
    time_for_set_in_seconds=DEFAULT_TIME_FOR_SET_IN_SECONDS,
) -> PerformedSet:
    return PerformedSet(
        set_number=set_number,
        reps=reps,
        weight=weight,
        time_for_set_in_seconds=time_for_set_in_seconds,
    )


def make_performed_exercise(
    exercise_id=DEFAULT_EXERCISE_ID,
    exercise_order=DEFAULT_EXERCISE_ORDER,
    sets: list[PerformedSet] | None = None,
) -> PerformedExercise:
    return PerformedExercise(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=sets or []
    )


def make_performed_set_input(
    set_number: int = DEFAULT_SET_NUMBER,
    reps: int = DEFAULT_REPS,
    weight: float = DEFAULT_WEIGHT,
    time_for_set_in_seconds: int = DEFAULT_TIME_FOR_SET_IN_SECONDS,
) -> PerformedSetInput:
    return PerformedSetInput(
        set_number=set_number,
        reps=reps,
        weight=weight,
        time_for_set_in_seconds=time_for_set_in_seconds,
    )


def make_performed_exercise_input(
    exercise_id: int = DEFAULT_EXERCISE_ID,
    exercise_order: int = DEFAULT_EXERCISE_ORDER,
    sets: list[PerformedSetInput] | None = None,
) -> PerformedExerciseInput:
    return PerformedExerciseInput(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=sets or []
    )


def make_workout_exercise_info(
    exercise_id: int = DEFAULT_EXERCISE_ID, exercise_order: int = DEFAULT_EXERCISE_ORDER
) -> WorkoutExerciseInfo:
    return WorkoutExerciseInfo(exercise_id=exercise_id, exercise_order=exercise_order)
