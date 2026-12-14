import pytest

from src.tests.unit.trainings.domain.helpers import make_day_exercise, make_training_day
from src.trainings.domain.exceptions.day_exercise import (
    DayExerciseNotFound,
    DayExerciseOrderIntegrityError,
)


def test_success() -> None:
    exercise_id = 1
    day_id = 1
    new_exercise_order = 2
    exercise = make_day_exercise(
        day_id=day_id, exercise_id=exercise_id, exercise_order=1
    )
    training_day = make_training_day(
        id=1,
        day_exercises=[
            exercise,
            make_day_exercise(day_id=day_id, exercise_id=2, exercise_order=2),
        ],
    )

    training_day.update_exercise(
        exercise_id=exercise_id, exercise_order=new_exercise_order
    )

    assert exercise.exercise_order.value == new_exercise_order


@pytest.mark.parametrize(
    "exercise_id, new_order, expected_id_order",
    [
        pytest.param(5, 3, [1, 2, 5, 3, 4], id="last_to_middle"),
        pytest.param(5, 1, [5, 1, 2, 3, 4], id="last_to_first"),
        pytest.param(1, 5, [2, 3, 4, 5, 1], id="first_to_last"),
        pytest.param(1, 3, [2, 3, 1, 4, 5], id="first_to_middle"),
        pytest.param(3, 5, [1, 2, 4, 5, 3], id="middle_to_last"),
        pytest.param(3, 1, [3, 1, 2, 4, 5], id="middle_to_first"),
    ],
)
def test_last_to_beggining(
    exercise_id: int, new_order: int, expected_id_order: list[int]
) -> None:
    day_id = 1
    training_day = make_training_day(
        id=day_id,
        day_exercises=[
            make_day_exercise(day_id=day_id, exercise_id=1, exercise_order=1),
            make_day_exercise(day_id=day_id, exercise_id=2, exercise_order=2),
            make_day_exercise(day_id=day_id, exercise_id=3, exercise_order=3),
            make_day_exercise(day_id=day_id, exercise_id=4, exercise_order=4),
            make_day_exercise(day_id=day_id, exercise_id=5, exercise_order=5),
        ],
    )

    training_day.update_exercise(exercise_id=exercise_id, exercise_order=new_order)

    current_id_order = [ex.exercise_id for ex in training_day.day_exercises]
    current_orders = [ex.exercise_order.value for ex in training_day.day_exercises]
    expected_orders = [1, 2, 3, 4, 5]

    assert current_id_order == expected_id_order
    assert current_orders == expected_orders


def test_invalid_order_gap() -> None:
    day_id = 1
    exercise_id = 1
    training_day = make_training_day(
        id=day_id,
        day_exercises=[
            make_day_exercise(day_id=day_id, exercise_id=exercise_id, exercise_order=1)
        ],
    )

    with pytest.raises(DayExerciseOrderIntegrityError):
        training_day.update_exercise(exercise_id=exercise_id, exercise_order=2)


def test_invalid_order() -> None:
    day_id = 1
    training_day = make_training_day(
        id=day_id, day_exercises=[make_day_exercise(day_id=day_id)]
    )

    with pytest.raises(DayExerciseOrderIntegrityError):
        training_day.update_exercise(exercise_id=1, exercise_order=0)


def test_not_found() -> None:
    training_day = make_training_day()

    with pytest.raises(DayExerciseNotFound):
        training_day.update_exercise(exercise_id=1, exercise_order=1)
