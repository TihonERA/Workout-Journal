from unittest.mock import AsyncMock

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.training_records.constants import (
    DEFAULT_EXERCISE_ID,
    DEFAULT_EXERCISE_ORDER,
    DEFAULT_FINISHED_AT,
    DEFAULT_ID,
    DEFAULT_NAME_TEXT,
    DEFAULT_STARTED_AT,
    DEFAULT_TIME_PERIOD,
    DEFAULT_TITLE,
    DEFAULT_USER_ID,
)
from src.tests.unit.training_records.factories import (
    make_performed_exercise,
    make_performed_exercise_input,
    make_performed_set,
    make_performed_set_input,
)
from src.tests.unit.training_records.fakes.fake_training_record_repository import (
    FakeTrainingRecordRepository,
)
from src.training_records.application.commands.create_training_record_for_workout import (
    CreateTrainingRecordForWorkout,
    IWorkoutInfoGateway,
)
from src.training_records.application.dto import (
    CreateTrainingRecordForWorkoutCommand,
    WorkoutExerciseInfo,
    WorkoutInfo,
)
from src.training_records.application.exceptions import EmptyWorkoutError
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.workout_exercise import WorkoutExercise
from src.training_records.domain.value_objects.workout_reference import WorkoutReference


@pytest.fixture
def mock_gateway() -> AsyncMock:
    return AsyncMock(spec=IWorkoutInfoGateway)


@pytest.fixture
def use_case(
    fake_uow: FakeUnitOfWork, mock_gateway: AsyncMock
) -> CreateTrainingRecordForWorkout:
    return CreateTrainingRecordForWorkout(
        unit_of_work=fake_uow, workout_exercise_gateway=mock_gateway
    )


DEFAULT_WORKOUT_ID = 1
DEFAULT_DAY_ID = 1


def make_workout_exercise_info(
    exercise_id: int = DEFAULT_EXERCISE_ID, exercise_order: int = DEFAULT_EXERCISE_ORDER
) -> WorkoutExerciseInfo:
    return WorkoutExerciseInfo(exercise_id=exercise_id, exercise_order=exercise_order)


def make_workout_exercise(
    exercise_id: int = DEFAULT_EXERCISE_ID, exercise_order: int = DEFAULT_EXERCISE_ORDER
) -> WorkoutExercise:
    return WorkoutExercise(exercise_id=exercise_id, exercise_order=exercise_order)


def make_workout_info(
    name: str = DEFAULT_NAME_TEXT, exercises: list[WorkoutExerciseInfo] | None = None
) -> WorkoutInfo:
    return WorkoutInfo(name=name, exercises=exercises or [])


async def test_success(
    mock_gateway: AsyncMock,
    use_case: CreateTrainingRecordForWorkout,
    tr_record_repo: FakeTrainingRecordRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    command = CreateTrainingRecordForWorkoutCommand(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        workout_id=DEFAULT_WORKOUT_ID,
        day_id=DEFAULT_DAY_ID,
        started_at=DEFAULT_STARTED_AT,
        finished_at=DEFAULT_FINISHED_AT,
        performed_exercises=[
            make_performed_exercise_input(sets=[make_performed_set_input()])
        ],
    )
    mock_gateway.get_exercises_from_workout.return_value = make_workout_info(
        exercises=[make_workout_exercise_info()]
    )

    expected = TrainingRecord.create_for_workout(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        workout_reference=WorkoutReference(
            workout_id=DEFAULT_WORKOUT_ID, day_id=DEFAULT_DAY_ID
        ),
        name=DEFAULT_TITLE,
        period=DEFAULT_TIME_PERIOD,
        workout_exercises=[make_workout_exercise()],
        performed_exercises=[make_performed_exercise(sets=[make_performed_set()])],
    )

    await use_case(command=command)

    training_record = await tr_record_repo.get_by_id(id=DEFAULT_ID)
    assert training_record == expected
    mock_gateway.get_exercises_from_workout.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, workout_id=DEFAULT_WORKOUT_ID, day_id=DEFAULT_DAY_ID
    )
    assert fake_uow.committed


async def test_empty_workout(
    mock_gateway: AsyncMock,
    use_case: CreateTrainingRecordForWorkout,
    tr_record_repo: FakeTrainingRecordRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    command = CreateTrainingRecordForWorkoutCommand(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        workout_id=DEFAULT_WORKOUT_ID,
        day_id=DEFAULT_DAY_ID,
        started_at=DEFAULT_STARTED_AT,
        finished_at=DEFAULT_FINISHED_AT,
        performed_exercises=[],
    )
    mock_gateway.get_exercises_from_workout.return_value = make_workout_info()

    with pytest.raises(EmptyWorkoutError):
        await use_case(command=command)

    training_record = await tr_record_repo.get_by_id(id=DEFAULT_ID)
    assert training_record is None
    mock_gateway.get_exercises_from_workout.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, workout_id=DEFAULT_WORKOUT_ID, day_id=DEFAULT_DAY_ID
    )
    assert not fake_uow.committed
