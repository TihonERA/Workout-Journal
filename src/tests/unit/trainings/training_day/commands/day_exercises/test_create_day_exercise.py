import pytest

from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.training_day.factories.training_day_factories import (
    DayExerciseDTOFactory,
    TrainingDayFactory,
)
from src.tests.unit.trainings.training_day.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.tests.unit.trainings.training_day.helpers import assert_same_tr_days
from src.trainings.training_day.application.commands.day_exercises.create_day_exercise import (
    CreateDayExerciseUseCase,
)
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayAccessDenied,
)


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> CreateDayExerciseUseCase:
    return CreateDayExerciseUseCase(fake_uow)


async def test_success(
    tr_day_factory: TrainingDayFactory,
    day_exercises_dto_factory: DayExerciseDTOFactory,
    use_case: CreateDayExerciseUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    training_day = await tr_day_factory.create_tr_day()

    assert training_day.day_exercises == []
    assert training_day.id is not None

    command = day_exercises_dto_factory.make_create_day_exercise_command(
        workout_id=training_day.workout_id,
        day_id=training_day.id,
    )

    await use_case(command)

    training_day_after_update = await tr_day_repo.get(training_day.id)

    assert training_day_after_update is not None
    assert len(training_day_after_update.day_exercises) == 1

    day_exercise = training_day_after_update.day_exercises[0]

    assert_same_tr_days(training_day, training_day_after_update)
    assert day_exercise.day_id == command.day_id
    assert day_exercise.exercise_id == command.exercise_id
    assert day_exercise.exercise_order.value == command.exercise_order

    assert fake_uow.committed


async def test_access_denied(
    tr_day_factory: TrainingDayFactory,
    day_exercises_dto_factory: DayExerciseDTOFactory,
    use_case: CreateDayExerciseUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout_id = 1
    different_workout_id = -1

    training_day = await tr_day_factory.create_tr_day(workout_id=workout_id)

    assert training_day.id is not None

    command = day_exercises_dto_factory.make_create_day_exercise_command(
        workout_id=different_workout_id,
        day_id=training_day.id,
    )

    with pytest.raises(TrainingDayAccessDenied):
        await use_case(command)

    training_day_after_update = await tr_day_repo.get(training_day.id)

    assert training_day_after_update is not None

    assert_same_tr_days(training_day, training_day_after_update)
    assert training_day.day_exercises == training_day_after_update.day_exercises

    assert not fake_uow.committed
