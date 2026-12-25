import pytest

from src.tests.unit.user.fakes.fake_user_repo import FakeUserRepo
from src.tests.unit.user.persisting_factories.persistent_user_factory import (
    PersistentUserFactory,
)


@pytest.fixture
def pers_user_factory(user_repo: FakeUserRepo) -> PersistentUserFactory:
    return PersistentUserFactory(user_repo=user_repo)
