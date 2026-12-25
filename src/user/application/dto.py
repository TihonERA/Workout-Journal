from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class UpdateUserProfileCommand:
    id: UUID
    name: str | None


@dataclass(frozen=True)
class UpdateUserCredentialsCommand:
    id: UUID
    login: str | None
    email: str | None
    password: str | None
    current_password: str
