import pytest

from src.tests.unit.trainings.helpers import make_training_day, make_workout
from src.trainings.domain.exceptions.training_day import TrainingDayNotFoundError


def test_find_day_success() -> None:
    day_id = 1
    day = make_training_day(id=day_id)
    workout = make_workout(id=1, training_days=[day])

    result = workout.find_day(day_id=day_id)

    assert day == result


def test_find_day_not_found() -> None:
    workout = make_workout()

    with pytest.raises(TrainingDayNotFoundError, match="Day with id: 1 was not found"):
        workout.find_day(day_id=1)
