from typing import Protocol
from uuid import UUID

from src.shared.application.ports import IUnitOfWork
from src.user.application.exceptions import (
    InvalidPasswordError,
    UserConcurrentlyDeletedError,
)
from src.user.application.ports import IPasswordVerifier
from src.user.domain.models.user import User


class IUserRepoDeleter(Protocol):
    async def get_by_id(self, id: UUID) -> User | None: ...
    async def delete(self, id: UUID) -> None: ...


class IUowUserRepoDeleter(IUnitOfWork, Protocol):
    @property
    def user_repo(self) -> IUserRepoDeleter: ...


class DeleteUser:
    def __init__(
        self, unit_of_work: IUowUserRepoDeleter, password_hasher: IPasswordVerifier
    ) -> None:
        self._uow = unit_of_work
        self._pass_hasher = password_hasher

    async def __call__(self, id: UUID, current_password: str) -> None:
        async with self._uow:
            user = await self._uow.user_repo.get_by_id(id=id)

            if user is None:
                raise UserConcurrentlyDeletedError(id=id)

            if not self._pass_hasher.verify_password(
                password=current_password, hashed_password=user.hashed_password
            ):
                raise InvalidPasswordError()

            await self._uow.user_repo.delete(id=id)
            await self._uow.commit()
