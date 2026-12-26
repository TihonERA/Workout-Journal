from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from src.user.application.dto import UserRead
from src.user.infrastructure.mappers.user_mapper import UserMapper
from src.user.infrastructure.models.user import UserModel


class UserReader:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: UUID) -> UserRead | None:
        user_model = await self._session.get(UserModel, id)

        if user_model is None or not user_model.is_active:
            return None

        return UserMapper.to_read(user_model=user_model)
