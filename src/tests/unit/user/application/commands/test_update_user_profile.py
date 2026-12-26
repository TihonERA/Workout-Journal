import pytest

from src.tests.unit.constants import DEFAULT_USER_ID
from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.user.constants import DEFAULT_NEW_NAME_TEXT
from src.tests.unit.user.factories import make_user
from src.tests.unit.user.fakes.fake_user_repo import FakeUserRepo
from src.tests.unit.user.persisting_factories.persistent_user_factory import (
    PersistentUserFactory,
)
from src.user.application.commands.update_user_profile import UpdateUserProfile
from src.user.application.dto import (
    UpdateUserProfileCommand,
)
from src.user.application.exceptions import UserConcurrentlyDeletedError


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> UpdateUserProfile:
    return UpdateUserProfile(unit_of_work=fake_uow)


async def test_success(
    pers_user_factory: PersistentUserFactory,
    use_case: UpdateUserProfile,
    user_repo: FakeUserRepo,
    fake_uow: FakeUnitOfWork,
) -> None:
    user = await pers_user_factory.create_user()
    assert user.id is not None
    command = UpdateUserProfileCommand(id=user.id, name=DEFAULT_NEW_NAME_TEXT)
    expected = make_user(id=user.id, name=DEFAULT_NEW_NAME_TEXT)

    await use_case(command=command)

    user = await user_repo.get_by_id(id=user.id)
    assert user == expected
    assert fake_uow.committed


async def test_concurrently_deleted(use_case: UpdateUserProfile) -> None:
    command = UpdateUserProfileCommand(id=DEFAULT_USER_ID, name=None)

    with pytest.raises(UserConcurrentlyDeletedError):
        await use_case(command=command)
