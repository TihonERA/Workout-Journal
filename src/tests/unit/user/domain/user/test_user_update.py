import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.constants import DEFAULT_TITLE
from src.tests.unit.user.constants import (
    DEFAULT_EMAIL,
    DEFAULT_HASHED_PASSWORD,
    DEFUAULT_LOGIN,
)
from src.tests.unit.user.factories import make_user
from src.user.domain.value_objects.email import Email
from src.user.domain.value_objects.login import Login

NEW_NAME = EntityTitle("new_name")
NEW_LOGIN = Login("new_login")
NEW_EMAIL = Email("new_email@gmail.com")
NEW_HASHED_PASSWORD = "new_hashed_password"


def test_success() -> None:
    user = make_user()

    user.update(
        name=NEW_NAME,
        login=NEW_LOGIN,
        email=NEW_EMAIL,
        hashed_password=NEW_HASHED_PASSWORD,
    )

    assert user.name == NEW_NAME
    assert user.login == NEW_LOGIN
    assert user.email == NEW_EMAIL
    assert user.hashed_password == NEW_HASHED_PASSWORD


@pytest.mark.parametrize(
    "update_kwargs, expected_values",
    [
        pytest.param(
            {"name": NEW_NAME},
            {
                "name": NEW_NAME,
                "login": DEFUAULT_LOGIN,
                "email": DEFAULT_EMAIL,
                "hashed_password": DEFAULT_HASHED_PASSWORD,
            },
            id="partial name",
        ),
        pytest.param(
            {"login": NEW_LOGIN},
            {
                "name": DEFAULT_TITLE,
                "login": NEW_LOGIN,
                "email": DEFAULT_EMAIL,
                "hashed_password": DEFAULT_HASHED_PASSWORD,
            },
            id="partial login",
        ),
        pytest.param(
            {"email": NEW_EMAIL},
            {
                "name": DEFAULT_TITLE,
                "login": DEFUAULT_LOGIN,
                "email": NEW_EMAIL,
                "hashed_password": DEFAULT_HASHED_PASSWORD,
            },
            id="partial email",
        ),
        pytest.param(
            {"hashed_password": NEW_HASHED_PASSWORD},
            {
                "name": DEFAULT_TITLE,
                "login": DEFUAULT_LOGIN,
                "email": DEFAULT_EMAIL,
                "hashed_password": NEW_HASHED_PASSWORD,
            },
        ),
    ],
)
def test_partial_update(update_kwargs: dict, expected_values: dict) -> None:
    user = make_user()

    user.update(**update_kwargs)

    assert user.name == expected_values["name"]
    assert user.login == expected_values["login"]
    assert user.email == expected_values["email"]
    assert user.hashed_password == expected_values["hashed_password"]
