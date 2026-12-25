from dataclasses import dataclass
from typing import Self
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.user.domain.exceptions.user import InvalidPasswordError
from src.user.domain.value_objects.email import Email
from src.user.domain.value_objects.login import Login


@dataclass
class User:
    id: UUID | None
    name: EntityTitle
    login: Login
    email: Email
    hashed_password: str

    @classmethod
    def create(
        cls, name: EntityTitle, login: Login, email: Email, hashed_password: str
    ) -> Self:
        return cls(
            id=None,
            name=name,
            login=login,
            email=email,
            hashed_password=hashed_password,
        )

    def ensure_can_modify(self, hashed_password: str) -> None:
        if hashed_password != self.hashed_password:
            raise InvalidPasswordError()

    def update(
        self,
        name: EntityTitle | None = None,
        login: Login | None = None,
        email: Email | None = None,
        hashed_password: str | None = None,
    ) -> None:
        if name is not None:
            self.name = name

        if login is not None:
            self.login = login

        if email is not None:
            self.email = email

        if hashed_password is not None:
            self.hashed_password = hashed_password
