import pytest

from src.tests.unit.training_records.constants import DEFAULT_WEIGHT
from src.training_records.domain.exceptions.weight import InvalidWeightError
from src.training_records.domain.value_objects.weight import Weight


def test_success() -> None:
    weight = Weight(value=DEFAULT_WEIGHT)

    assert weight.value == DEFAULT_WEIGHT


def test_below_zero() -> None:
    with pytest.raises(InvalidWeightError):
        Weight(value=-1)
