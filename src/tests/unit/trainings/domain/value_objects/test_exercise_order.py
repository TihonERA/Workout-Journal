import pytest

from src.trainings.domain.exceptions.day_exercise import (
    DayExerciseOrderIntegrityError,
)
from src.trainings.domain.value_objects.exercise_order import ExerciseOrder


def test_under_lowest_border() -> None:
    with pytest.raises((DayExerciseOrderIntegrityError)):
        ExerciseOrder(0)
