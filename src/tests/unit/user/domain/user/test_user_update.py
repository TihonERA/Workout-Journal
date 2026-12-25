from src.tests.unit.user.constants import (
    DEFAULT_NEW_EMAIL,
    DEFAULT_NEW_HASHED_PASSWORD,
    DEFAULT_NEW_LOGIN,
    DEFAULT_NEW_NAME,
)
from src.tests.unit.user.factories import make_user


def test_change_name() -> None:
    user = make_user()

    user.change_name(new_name=DEFAULT_NEW_NAME)

    assert user.name == DEFAULT_NEW_NAME


def test_change_login() -> None:
    user = make_user()

    user.change_login(new_login=DEFAULT_NEW_LOGIN)

    assert user.login == DEFAULT_NEW_LOGIN


def test_change_email() -> None:
    user = make_user()

    user.change_email(new_email=DEFAULT_NEW_EMAIL)

    assert user.email == DEFAULT_NEW_EMAIL


def test_change_password() -> None:
    user = make_user()

    user.change_password(new_hashed_password=DEFAULT_NEW_HASHED_PASSWORD)

    assert user.hashed_password == DEFAULT_NEW_HASHED_PASSWORD
