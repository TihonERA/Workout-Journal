import pytest

from src.tests.unit.trainings.domain.helpers import make_day_exercise, make_training_day
from src.trainings.domain.exceptions.day_exercise import DayExerciseNotFound


def test_success() -> None:
    day_id = 1
    exercise_id = 1
    training_day = make_training_day(
        id=day_id,
        day_exercises=[make_day_exercise(day_id=day_id, exercise_id=exercise_id)],
    )

    training_day.delete_exercise(exercise_id=exercise_id)

    assert len(training_day.day_exercises) == 0


@pytest.mark.parametrize(
    "exercise_id, expected_id_order",
    [
        pytest.param(1, [2, 3, 4, 5], id="at_beggining"),
        pytest.param(3, [1, 2, 4, 5], id="at_middle"),
    ],
)
def test_shifts_order(exercise_id: int, expected_id_order: list[int]) -> None:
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

    training_day.delete_exercise(exercise_id=exercise_id)

    current_id_order = [ex.exercise_id for ex in training_day.day_exercises]
    current_orders = [ex.exercise_order.value for ex in training_day.day_exercises]
    expected_orders = [1, 2, 3, 4]

    assert current_id_order == expected_id_order
    assert current_orders == expected_orders


def test_not_found() -> None:
    training_day = make_training_day()

    with pytest.raises(DayExerciseNotFound):
        training_day.delete_exercise(exercise_id=1)
