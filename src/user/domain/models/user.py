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

    def change_name(self, new_name: EntityTitle) -> None:
        if self.name == new_name:
            return

        self.name = new_name

    def change_login(self, new_login: Login) -> None:
        if self.login == new_login:
            return

        self.login = new_login

    def change_email(self, new_email: Email) -> None:
        if self.email == new_email:
            return

        self.email = new_email

    def change_password(self, new_hashed_password: str) -> None:
        self.hashed_password = new_hashed_password
