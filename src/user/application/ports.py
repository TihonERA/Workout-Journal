from typing import Protocol
from uuid import UUID

from src.shared.application.ports import IUnitOfWork
from src.user.domain.models.user import User


class IUserRepoUpdater(Protocol):
    async def get_by_id(self, id: UUID) -> User | None: ...
    async def save(self, user: User) -> None: ...


class IPasswordVerifier(Protocol):
    async def verify_password(self, password: str, hashed_password: str) -> bool: ...


class IUowUserRepoUpdater(IUnitOfWork, Protocol):
    @property
    def user_repo(self) -> IUserRepoUpdater: ...
