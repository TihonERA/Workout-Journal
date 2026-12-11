from uuid import UUID, uuid4

from faker import Faker

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.trainings.workout.fake_objects.fake_workout_repository import (
    FakeWorkoutRepository,
)
from src.trainings.workout.application.dto import (
    CreateWorkoutCommand,
    UpdateWorkoutCommand,
)
from src.trainings.workout.domain.workout_model import Workout


class WorkoutDTOFactory:
    def __init__(self, faker: Faker) -> None:
        self.faker = faker

    def make_create_workout_command(
        self,
        name: str | None = None,
        description: str | None = None,
        public: bool = False,
    ) -> CreateWorkoutCommand:
        return CreateWorkoutCommand(
            user_id=uuid4(),
            name=name if name is not None else self.faker.name(),
            description=description,
            public=public,
        )

    def make_update_workout_command(
        self,
        user_id: UUID,
        workout_id: int,
        name: str | None = None,
        description: str | None = None,
        public: bool = False,
    ) -> UpdateWorkoutCommand:
        return UpdateWorkoutCommand(
            user_id=user_id,
            workout_id=workout_id,
            name=name,
            description=description,
            public=public,
        )


class WorkoutFactory:
    def __init__(self, workout_repo: FakeWorkoutRepository, faker: Faker) -> None:
        self.workout_repo = workout_repo
        self.faker = faker

    async def create_workout(
        self,
        name: str | None = None,
        description: str | None = None,
        public: bool = False,
    ) -> Workout:
        workout = Workout.create(
            user_id=uuid4(),
            name=EntityTitle(name if name is not None else self.faker.name()),
            description=description,
            public=public,
        )

        return await self.workout_repo.create(workout)
