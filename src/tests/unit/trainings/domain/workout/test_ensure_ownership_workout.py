from uuid import uuid4

import pytest

from src.tests.unit.trainings.domain.helpers import make_workout
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied


def test_success() -> None:
    user_id = uuid4()
    workout = make_workout(user_id=user_id)

    workout.ensure_ownership(user_id=user_id)


def test_failure() -> None:
    owner_user_id = uuid4()
    other_user_id = uuid4()
    workout = make_workout(user_id=owner_user_id)

    with pytest.raises(WorkoutAccessDenied, match="Access to this workout was denied"):
        workout.ensure_ownership(user_id=other_user_id)
