import pytest

from src.tests.unit.trainings.domain.helpers import make_day_exercise, make_training_day
from src.trainings.domain.exceptions.day_exercise import DayExerciseOrderIntegrityError
from src.trainings.domain.exceptions.training_day import TrainingDayIdentityMissingError


def test_success() -> None:
    training_day = make_training_day()

    training_day.add_exercise(exercise_id=1, exercise_order=1)

    assert len(training_day.day_exercises) == 1


def test_missing_identity() -> None:
    training_day = make_training_day(id=None)

    with pytest.raises(
        TrainingDayIdentityMissingError,
        match="Cannot add or update day exercise in a training day without identity",
    ):
        training_day.add_exercise(exercise_id=1, exercise_order=1)

    assert len(training_day.day_exercises) == 0


@pytest.mark.parametrize(
    "new_order, expected_ids",
    [
        pytest.param(1, [6, 1, 2, 3, 4, 5], id="at_beginning"),
        pytest.param(3, [1, 2, 6, 3, 4, 5], id="at_middle"),
        pytest.param(6, [1, 2, 3, 4, 5, 6], id="at_end"),
    ],
)
def test_shifts_orders(new_order: int, expected_ids: list[int]) -> None:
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

    training_day.add_exercise(exercise_id=6, exercise_order=new_order)

    current_ids = [ex.exercise_id for ex in training_day.day_exercises]
    current_orders = [ex.exercise_order.value for ex in training_day.day_exercises]
    expected_orders = [1, 2, 3, 4, 5, 6]
    assert current_ids == expected_ids
    assert current_orders == expected_orders


def test_invalid_order_gap() -> None:
    training_day = make_training_day()

    with pytest.raises(DayExerciseOrderIntegrityError):
        training_day.add_exercise(exercise_id=1, exercise_order=2)


def test_invalid_order() -> None:
    training_day = make_training_day()

    with pytest.raises(DayExerciseOrderIntegrityError):
        training_day.add_exercise(exercise_id=1, exercise_order=0)
