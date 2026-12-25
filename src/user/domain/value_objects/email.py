from dataclasses import dataclass
from typing import ClassVar

from src.user.domain.exceptions.user import (
    InvalidEmailFormatError,
    InvalidEmailLengthError,
)


@dataclass(frozen=True)
class Email:
    value: str

    _MAX_LENGTH: ClassVar[int] = 254

    def __post_init__(self) -> None:
        clean_value = "".join(self.value.split())

        if len(clean_value) > self._MAX_LENGTH:
            raise InvalidEmailLengthError(max_length=self._MAX_LENGTH)

        if "@" not in clean_value or "." not in clean_value:
            raise InvalidEmailFormatError()

        object.__setattr__(self, "value", clean_value)
