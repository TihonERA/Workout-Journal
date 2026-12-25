import pytest

from src.tests.unit.user.constants import DEFAULT_LOGIN_TEXT
from src.user.domain.exceptions.user import InvalidLoginError
from src.user.domain.value_objects.login import Login


def test_success() -> None:
    login = Login(value=DEFAULT_LOGIN_TEXT)

    assert login.value == DEFAULT_LOGIN_TEXT


@pytest.mark.parametrize(
    "login",
    [
        pytest.param("lo", id="short login"),
        pytest.param(f"{"login" * 10}", id="big login"),
    ],
)
def test_invalid_length(login: str) -> None:
    with pytest.raises(InvalidLoginError):
        Login(value=login)
