from uuid import uuid4

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.trainings.fakes.fake_workout_repository import (
    FakeWorkoutRepository,
)
from src.trainings.domain.models.workout import Workout


class WorkoutFactory:
    def __init__(self, workout_repo: FakeWorkoutRepository) -> None:
        self.workout_repo = workout_repo

    async def create_workout(
        self,
        name: str = "workout",
        description: str | None = None,
        public: bool = False,
    ) -> Workout:
        workout = Workout.create(
            user_id=uuid4(),
            name=EntityTitle(value=name),
            description=description,
            public=public,
        )

        return await self.workout_repo.create(workout)
