import pytest

from src.tests.unit.constants import DEFAULT_USER_ID
from src.tests.unit.user.fakes.fake_user_repo import FakeUserRepo
from src.tests.unit.user.persisting_factories.persistent_user_factory import (
    PersistentUserFactory,
)
from src.user.application.exceptions import UserNotFoundError
from src.user.application.queries.get_user import GetUser


@pytest.fixture
def use_case(user_repo: FakeUserRepo) -> GetUser:
    return GetUser(user_reader=user_repo)


async def test_success(
    pers_user_factory: PersistentUserFactory,
    use_case: GetUser,
) -> None:
    user = await pers_user_factory.create_user()
    assert user.id is not None

    fetched_user = await use_case(id=user.id)

    assert fetched_user == user


async def test_not_found(use_case: GetUser) -> None:
    with pytest.raises(UserNotFoundError):
        await use_case(id=DEFAULT_USER_ID)
