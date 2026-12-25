
from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.user.factories import make_user
from src.user.domain.value_objects.email import Email
from src.user.domain.value_objects.login import Login


def test_change_name() -> None:
    user = make_user()
    NEW_NAME = EntityTitle("new_name")

    user.change_name(new_name=NEW_NAME)

    assert user.name == NEW_NAME


def test_change_login() -> None:
    user = make_user()
    NEW_LOGIN = Login("new_login")

    user.change_login(new_login=NEW_LOGIN)

    assert user.login == NEW_LOGIN


def test_change_email() -> None:
    user = make_user()
    NEW_EMAIL = Email("new_email@gmail.com")

    user.change_email(new_email=NEW_EMAIL)

    assert user.email == NEW_EMAIL


def test_change_password() -> None:
    user = make_user()
    NEW_HASHED_PASSWORD = "new_hashed_password"

    user.change_password(new_hashed_password=NEW_HASHED_PASSWORD)

    assert user.hashed_password == NEW_HASHED_PASSWORD
