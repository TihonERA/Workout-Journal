from src.tests.unit.constants import DEFAULT_TITLE
from src.tests.unit.user.constants import (
    DEFAULT_EMAIL,
    DEFAULT_HASHED_PASSWORD,
    DEFUAULT_LOGIN,
)
from src.user.domain.models.user import User


def test_success() -> None:
    user = User.create(
        name=DEFAULT_TITLE,
        login=DEFUAULT_LOGIN,
        email=DEFAULT_EMAIL,
        hashed_password=DEFAULT_HASHED_PASSWORD,
    )

    assert user.name == DEFAULT_TITLE
    assert user.login == DEFUAULT_LOGIN
    assert user.email == DEFAULT_EMAIL
    assert user.hashed_password == DEFAULT_HASHED_PASSWORD
