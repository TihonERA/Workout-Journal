import pytest

from src.tests.unit.user.constants import DEFAULT_HASHED_PASSWORD
from src.tests.unit.user.factories import make_user
from src.user.domain.exceptions.user import InvalidPasswordError


def test_success() -> None:
    user = make_user()
    user.ensure_can_modify(hashed_password=DEFAULT_HASHED_PASSWORD)


def test_invalid_password() -> None:
    user = make_user()
    invalid_password = "invalid_password"

    with pytest.raises(InvalidPasswordError):
        user.ensure_can_modify(hashed_password=invalid_password)
