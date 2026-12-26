from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from src.user.infrastructure.models.user import UserModel


class UserRepo:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, id: UUID) -> User | None:
        user = await self._session.get(UserModel, id, with_for_update=True)

        if user is None:
            return user

        return user
