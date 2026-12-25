from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.constants import DEFAULT_NAME_TEXT
from src.tests.unit.user.constants import (
    DEFAULT_EMAIL_TEXT,
    DEFAULT_HASHED_PASSWORD,
    DEFAULT_LOGIN_TEXT,
)
from src.user.domain.models.user import User
from src.user.domain.value_objects.email import Email
from src.user.domain.value_objects.login import Login


def make_user(
    id: UUID | None = None,
    name: str = DEFAULT_NAME_TEXT,
    login: str = DEFAULT_LOGIN_TEXT,
    email: str = DEFAULT_EMAIL_TEXT,
    hashed_password: str = DEFAULT_HASHED_PASSWORD,
) -> User:
    return User(
        id=id,
        name=EntityTitle(name),
        login=Login(login),
        email=Email(email),
        hashed_password=hashed_password,
    )
