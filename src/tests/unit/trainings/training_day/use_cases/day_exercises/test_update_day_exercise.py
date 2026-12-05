import pytest

from src.tests.unit.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.training_day_factories import TrainingDayFactory
from src.tests.unit.trainings.training_day.helpers import get_exercise_id_order
from src.trainings.application.dto.training_day import UpdateDayExerciseCommand
from src.trainings.application.use_cases.training_day.day_exercise.update_day_exercise import (
    UpdateDayExerciseUseCase,
)


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> UpdateDayExerciseUseCase:
    return UpdateDayExerciseUseCase(fake_uow)


async def test_success(
    tr_day_factory: TrainingDayFactory,
    use_case: UpdateDayExerciseUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    training_day = await tr_day_factory.create_tr_day()
    await tr_day_factory.create_day_exercises_in_training_day(training_day)

    assert training_day.id is not None
    assert get_exercise_id_order(training_day) == [1, 2, 3]

    exercise_id = 3

    command = UpdateDayExerciseCommand(
        workout_id=training_day.workout_id,
        day_id=training_day.id,
        exercise_id=exercise_id,
        exercise_order=1,
    )

    result = await use_case(command=command)

    saved_day = await tr_day_repo.get(training_day.id)
    assert saved_day is not None

    assert result == saved_day
    assert get_exercise_id_order(saved_day) == [3, 1, 2]

    assert fake_uow.committed
