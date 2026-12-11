import pytest

from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.training_day.factories.training_day_factories import (
    TrainingDayFactory,
)
from src.tests.unit.trainings.training_day.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.tests.unit.trainings.training_day.helpers import get_exercise_id_order
from src.trainings.training_day.application.commands.day_exercises.update_day_exercise import (
    UpdateDayExerciseUseCase,
)
from src.trainings.training_day.application.dto import UpdateDayExerciseCommand
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayAccessDenied,
    TrainingDayNotFound,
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


async def test_not_found(use_case: UpdateDayExerciseUseCase) -> None:
    command = UpdateDayExerciseCommand(
        workout_id=-1, day_id=-1, exercise_id=1, exercise_order=1
    )

    with pytest.raises(TrainingDayNotFound):
        await use_case(command=command)


async def test_access_denied(
    tr_day_factory: TrainingDayFactory,
    use_case: UpdateDayExerciseUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout_id = 1
    unknown_workout_id = -1

    training_day = await tr_day_factory.create_tr_day(workout_id=workout_id)
    await tr_day_factory.create_day_exercises_in_training_day(training_day=training_day)

    assert training_day.id is not None
    assert get_exercise_id_order(training_day) == [1, 2, 3]

    command = UpdateDayExerciseCommand(
        workout_id=unknown_workout_id,
        day_id=training_day.id,
        exercise_id=1,
        exercise_order=3,
    )

    with pytest.raises(TrainingDayAccessDenied):
        await use_case(command=command)

    saved_day = await tr_day_repo.get(id=training_day.id)
    assert saved_day is not None

    assert training_day == saved_day
    assert not fake_uow.committed
