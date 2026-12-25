from dataclasses import dataclass
from typing import ClassVar

from src.user.domain.exceptions.user import InvalidLoginError


@dataclass(frozen=True)
class Login:
    value: str

    _MIN_LENGTH: ClassVar[int] = 3
    _MAX_LENGTH: ClassVar[int] = 32

    def __post_init__(self) -> None:
        clean_value = "".join(self.value.split())

        if not (self._MIN_LENGTH <= len(clean_value) <= self._MAX_LENGTH):
            raise InvalidLoginError(
                min_length=self._MIN_LENGTH, max_length=self._MAX_LENGTH
            )

        object.__setattr__(self, "value", clean_value)
