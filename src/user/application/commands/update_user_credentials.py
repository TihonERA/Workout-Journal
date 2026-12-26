from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.user.application.dto import UpdateUserCredentialsCommand
from src.user.application.exceptions import (
    InvalidPasswordError,
    UserAlreadyExistsError,
    UserConcurrentlyDeletedError,
)
from src.user.application.ports import IUserRepoUpdater
from src.user.domain.models.user import User
from src.user.domain.value_objects.email import Email
from src.user.domain.value_objects.login import Login


class IUserRepoEditor(IUserRepoUpdater, Protocol):
    async def exists_by_login(self, login: str) -> bool: ...
    async def exists_by_email(self, email: str) -> bool: ...


class IUowUserRepoEditor(IUnitOfWork, Protocol):
    @property
    def user_repo(self) -> IUserRepoEditor: ...


class IPasswordHasher(Protocol):
    def hash_password(self, password: str) -> str: ...
    def verify_password(self, password: str, hashed_password: str) -> bool: ...


class UpdateUserCredentials:
    def __init__(
        self, unit_of_work: IUowUserRepoEditor, password_hasher: IPasswordHasher
    ) -> None:
        self._uow = unit_of_work
        self._pass_hasher = password_hasher

    async def __call__(self, command: UpdateUserCredentialsCommand) -> User:
        async with self._uow:
            user = await self._uow.user_repo.get_by_id(id=command.id)

            if user is None:
                raise UserConcurrentlyDeletedError(id=command.id)

            if not self._pass_hasher.verify_password(
                password=command.current_password, hashed_password=user.hashed_password
            ):
                raise InvalidPasswordError()

            if (
                command.login is None
                and command.email is None
                and command.password is None
            ):
                return user

            if command.login is not None:
                if await self._uow.user_repo.exists_by_login(login=command.login):
                    raise UserAlreadyExistsError()
                user.change_login(new_login=Login(value=command.login))

            if command.email is not None:
                if await self._uow.user_repo.exists_by_email(email=command.email):
                    raise UserAlreadyExistsError()
                user.change_email(new_email=Email(value=command.email))

            if command.password is not None:
                hashed_password = self._pass_hasher.hash_password(
                    password=command.password
                )
                user.change_password(new_hashed_password=hashed_password)

            await self._uow.user_repo.save(user=user)
            await self._uow.commit()

            return user
