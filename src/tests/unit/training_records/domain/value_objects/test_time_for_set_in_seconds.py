import pytest

from src.tests.unit.training_records.constants import DEFAULT_TIME_FOR_SET_IN_SECONDS
from src.training_records.domain.exceptions.time_for_set_in_seconds import (
    InvalidTimeForSetInSeconds,
)
from src.training_records.domain.value_objects.time_for_set_in_seconds import (
    TimeForSetInSeconds,
)


def test_success() -> None:
    time = TimeForSetInSeconds(value=DEFAULT_TIME_FOR_SET_IN_SECONDS)

    assert time.value == DEFAULT_TIME_FOR_SET_IN_SECONDS


def test_below_zero() -> None:
    with pytest.raises(InvalidTimeForSetInSeconds):
        TimeForSetInSeconds(value=-1)
