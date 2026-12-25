from typing import Self

from src.tests.unit.training_records.fakes.fake_training_record_repository import (
    FakeTrainingRecordRepository,
)
from src.tests.unit.trainings.fakes.fake_workout_repository import (
    FakeWorkoutRepository,
)
from src.tests.unit.user.fakes.fake_user_repo import FakeUserRepo


class FakeUnitOfWork:
    def __init__(
        self,
        workout_repo: FakeWorkoutRepository,
        training_record_repo: FakeTrainingRecordRepository,
        user_repo: FakeUserRepo,
    ) -> None:
        self.workout_repo = workout_repo
        self.tr_record_repo = training_record_repo
        self.user_repo = user_repo
        self.committed = False

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        pass

    async def commit(self) -> None:
        self.committed = True

    async def rollback(self) -> None:
        pass
