import pytest

from src.tests.unit.training_records.constants import DEFAULT_REPS
from src.training_records.domain.exceptions.reps import InvalidRepsError
from src.training_records.domain.value_objects.reps import Reps


def test_success() -> None:
    reps = Reps(value=DEFAULT_REPS)

    assert reps.value == DEFAULT_REPS


def test_below_one() -> None:
    with pytest.raises(InvalidRepsError):
        Reps(value=0)
