from random import randint

from faker import Faker

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.trainings.training_day.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.tests.unit.trainings.training_day.helpers import create_day_exercises
from src.trainings.training_day.application.dto import (
    CreateDayExerciseCommand,
    CreateTrainingDayCommand,
    UpdateTrainingDayCommand,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay
from src.trainings.training_day.domain.value_objects.day_order import DayOrder


class TrainingDayDTOFactory:
    def __init__(self, faker: Faker) -> None:
        self.faker = faker

    def make_create_tr_day_command(
        self,
        workout_id: int,
        name: str | None = None,
        day_order: int | None = None,
    ) -> CreateTrainingDayCommand:
        return CreateTrainingDayCommand(
            workout_id=workout_id,
            name=name if name is not None else self.faker.name(),
            day_order=day_order if day_order is not None else randint(1, 7),
        )

    def make_update_tr_day_command(
        self,
        day_id: int,
        workout_id: int,
        name: str | None = None,
        day_order: int | None = None,
    ) -> UpdateTrainingDayCommand:
        return UpdateTrainingDayCommand(
            day_id=day_id, workout_id=workout_id, name=name, day_order=day_order
        )


class TrainingDayFactory:
    def __init__(
        self,
        tr_day_repo: FakeTrainingDayRepository,
        faker: Faker,
    ) -> None:
        self.tr_day_repo = tr_day_repo
        self.faker = faker

    async def create_tr_day(
        self,
        workout_id: int = -1,
        name: str | None = None,
        day_order: int | None = None,
    ) -> TrainingDay:
        training_day = TrainingDay.create(
            workout_id=workout_id,
            name=EntityTitle(name if name is not None else self.faker.name()),
            day_order=DayOrder(day_order if day_order is not None else randint(1, 7)),
        )

        return await self.tr_day_repo.create(training_day)

    async def create_day_exercises_in_training_day(
        self, training_day: TrainingDay, count_of_day_exercises: int = 3
    ) -> None:
        create_day_exercises(training_day, count=count_of_day_exercises)

        await self.tr_day_repo.save(training_day)


class DayExerciseDTOFactory:
    def __init__(self, faker: Faker) -> None:
        self.faker = faker

    def make_create_day_exercise_command(
        self,
        workout_id: int,
        day_id: int,
        exercise_id: int | None = None,
        exercise_order: int | None = None,
    ) -> CreateDayExerciseCommand:
        return CreateDayExerciseCommand(
            workout_id=workout_id,
            day_id=day_id,
            exercise_id=exercise_id or randint(1, 10),
            exercise_order=exercise_order or 1,
        )
