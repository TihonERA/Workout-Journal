from src.shared.domain.value_objects.entity_title import EntityTitle
from src.user.application.dto import UpdateUserProfileCommand
from src.user.application.exceptions import UserConcurrentlyDeletedError
from src.user.application.ports import IUowUserRepoUpdater
from src.user.domain.models.user import User


class UpdateUserProfile:
    def __init__(self, unit_of_work: IUowUserRepoUpdater) -> None:
        self._uow = unit_of_work

    async def __call__(self, command: UpdateUserProfileCommand) -> User:
        async with self._uow:
            user = await self._uow.user_repo.get_by_id(id=command.id)

            if user is None:
                raise UserConcurrentlyDeletedError(id=command.id)

            if command.name is None:
                return user

            user.change_name(new_name=EntityTitle(value=command.name))

            await self._uow.user_repo.save(user=user)
            await self._uow.commit()

            return user
