from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class UpdateUserProfileCommand:
    id: UUID
    name: str | None


@dataclass(frozen=True)
class UpdateUserCredentialsCommand:
    id: UUID
    current_password: str
    login: str | None = None
    email: str | None = None
    password: str | None = None


@dataclass(frozen=True)
class UserRead:
    id: UUID
    name: str
    login: str
    email: str
