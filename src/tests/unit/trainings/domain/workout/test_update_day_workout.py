import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.trainings.domain.helpers import make_training_day, make_workout
from src.trainings.domain.exceptions.training_day import TrainingDayOrderConflictError
from src.trainings.domain.value_objects.day_order import DayOrder


def test_success() -> None:
    day_id = 1
    day = make_training_day(id=day_id, day_order=1)
    workout = make_workout(id=1, training_days=[day])
    new_name = EntityTitle(value="new name")
    new_day_order = DayOrder(value=2)

    workout.update_day(day_id=day_id, name=new_name, day_order=new_day_order)

    assert day.name == new_name
    assert day.day_order == new_day_order


def test_order_conflict() -> None:
    day_id = 1
    day_order = 1
    second_day_order = 2
    day = make_training_day(id=day_id, day_order=day_order)
    other_day = make_training_day(day_order=second_day_order)
    workout = make_workout(id=1, training_days=[day, other_day])

    with pytest.raises(
        TrainingDayOrderConflictError,
        match="Training day with order 2 already exists in this workout",
    ):
        workout.update_day(day_id=day_id, day_order=DayOrder(value=second_day_order))

    assert day.day_order.value == 1


INITIAL_NAME = EntityTitle(value="initial name")
INITIAL_DAY_ORDER = DayOrder(value=1)

NEW_NAME = EntityTitle(value="new_name")
NEW_DAY_ORDER = DayOrder(value=2)


@pytest.mark.parametrize(
    "update_kwargs, expected_values",
    [
        pytest.param(
            {"name": NEW_NAME},
            {"name": NEW_NAME, "day_order": INITIAL_DAY_ORDER},
            id="partial_name",
        ),
        pytest.param(
            {"day_order": NEW_DAY_ORDER},
            {"name": INITIAL_NAME, "day_order": NEW_DAY_ORDER},
            id="partial_day_order",
        ),
    ],
)
def test_partial(update_kwargs: dict, expected_values: dict) -> None:
    day_id = 1
    day = make_training_day(
        id=day_id, name=INITIAL_NAME.value, day_order=INITIAL_DAY_ORDER.value
    )
    workout = make_workout(id=1, training_days=[day])

    workout.update_day(day_id=day_id, **update_kwargs)

    assert day.name == expected_values["name"]
    assert day.day_order == expected_values["day_order"]
