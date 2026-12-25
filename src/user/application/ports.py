from typing import Protocol
from uuid import UUID

from src.shared.application.ports import IUnitOfWork
from src.user.domain.models.user import User


class IUserRepoUpdater(Protocol):
    async def get_by_id(self, id: UUID) -> User: ...
    async def save(self, user: User) -> User: ...


class IUowUserRepoUpdater(IUnitOfWork, Protocol):
    @property
    def user_repo(self) -> IUserRepoUpdater: ...
