import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.trainings.domain.helpers import make_training_day, make_workout
from src.trainings.domain.exceptions.training_day import TrainingDayOrderConflictError
from src.trainings.domain.exceptions.workout import WorkoutIdentityMissingError
from src.trainings.domain.value_objects.day_order import DayOrder


def test_success() -> None:
    workout = make_workout(id=1)
    day_name = EntityTitle(value="new_name")
    day_order = DayOrder(value=1)

    workout.add_day(name=day_name, day_order=day_order)

    assert len(workout.training_days) == 1
    day = workout.training_days[0]
    assert day.name == day_name
    assert day.day_order == day_order
    assert day.workout_id == workout.id


def test_without_workout_identity():
    workout = make_workout()

    with pytest.raises(
        WorkoutIdentityMissingError,
        match="Cannot add or update training day in a workout without identity",
    ):
        workout.add_day(name=EntityTitle(value="name"), day_order=DayOrder(value=1))

    assert len(workout.training_days) == 0


def test_order_conflict() -> None:
    workout = make_workout(id=1, training_days=[make_training_day(day_order=1)])

    with pytest.raises(
        TrainingDayOrderConflictError,
        match="Training day with order 1 already exists in this workout",
    ):
        workout.add_day(name=EntityTitle(value="name"), day_order=DayOrder(value=1))

    assert len(workout.training_days) == 1
