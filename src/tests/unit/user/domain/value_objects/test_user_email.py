import pytest

from src.tests.unit.user.constants import DEFAULT_EMAIL_TEXT
from src.user.domain.exceptions.user import (
    InvalidEmailFormatError,
    InvalidEmailLengthError,
)
from src.user.domain.value_objects.email import Email


def test_success() -> None:
    email = Email(value=DEFAULT_EMAIL_TEXT)

    assert email.value == DEFAULT_EMAIL_TEXT


def test_invalid_length() -> None:
    very_long_email = f"{"long" * 100}@mail.com"

    with pytest.raises(InvalidEmailLengthError):
        Email(value=very_long_email)


@pytest.mark.parametrize(
    "mail",
    [
        pytest.param("mail.com", id="mail without @"),
        pytest.param("mail@gmailru", id="mail without ."),
        pytest.param("mailgmailru", id="mail without both @ and ."),
    ],
)
def test_invalid_format(mail: str) -> None:
    with pytest.raises(InvalidEmailFormatError):
        Email(value=mail)
