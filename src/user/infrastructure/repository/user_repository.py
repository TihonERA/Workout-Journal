from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from src.user.application.exceptions import (
    UserConcurrentlyDeletedError,
    UserNotCreatedError,
)
from src.user.domain.models.user import User
from src.user.infrastructure.mappers.user_mapper import UserMapper
from src.user.infrastructure.models.user import UserModel


class UserRepo:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def _get_model(self, id: UUID) -> UserModel | None:
        return await self._session.get(UserModel, id, with_for_update=True)

    async def get_by_id(self, id: UUID) -> User | None:
        user_model = await self._get_model(id=id)

        if user_model is None or not user_model.is_active:
            return None

        return UserMapper.to_domain(user_model=user_model)

    async def create(self, user: User) -> User:
        user_model = UserMapper.to_orm(user=user)

        self._session.add(user_model)
        await self._session.flush()

        return UserMapper.to_domain(user_model=user_model)

    async def save(self, user: User) -> None:
        if user.id is None:
            raise UserNotCreatedError()

        user_model = await self._get_model(id=user.id)

        if user_model is None or not user_model.is_active:
            raise UserConcurrentlyDeletedError(id=user.id)

        user_model.name = user.name.value
        user_model.login = user.login.value
        user_model.email = user.email.value
        user_model.hash_password = user.hashed_password

        await self._session.flush()

    async def delete(self, id: UUID) -> None:
        user_model = await self._get_model(id=id)

        if user_model is None or not user_model.is_active:
            raise UserConcurrentlyDeletedError(id=id)

        user_model.is_active = False
        await self._session.flush()
