import pytest

from src.tests.unit.trainings.helpers import make_training_day, make_workout
from src.trainings.domain.exceptions.training_day import TrainingDayNotFoundError


def test_delete_day_success() -> None:
    day_id = 1
    day = make_training_day(id=day_id)
    workout = make_workout(id=1, training_days=[day])

    workout.delete_day(day_id=day_id)

    assert len(workout.training_days) == 0


def test_delete_day_not_foundd() -> None:
    workout = make_workout(id=1)

    with pytest.raises(TrainingDayNotFoundError, match="Day with id: 1 was not found"):
        workout.delete_day(day_id=1)
