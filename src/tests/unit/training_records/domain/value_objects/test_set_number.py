import pytest

from src.tests.unit.training_records.constants import DEFAULT_SET_NUMBER
from src.training_records.domain.exceptions.set_number import InvalidSetNumber
from src.training_records.domain.value_objects.set_number import SetNumber


def test_success() -> None:
    set_number = SetNumber(value=DEFAULT_SET_NUMBER)

    assert set_number.value == DEFAULT_SET_NUMBER


def test_below_one() -> None:
    with pytest.raises(InvalidSetNumber):
        SetNumber(value=0)
