import pytest

from src.shared.domain.exceptions import InvalidExerciseOrderError
from src.shared.domain.value_objects.exercise_order import ExerciseOrder


def test_under_lowest_border() -> None:
    with pytest.raises(InvalidExerciseOrderError):
        ExerciseOrder(0)
