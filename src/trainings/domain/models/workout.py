from dataclasses import dataclass
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.domain.exceptions.training_day import (
    TrainingDayNotFoundError,
    TrainingDayOrderConflictError,
)
from src.trainings.domain.exceptions.workout import (
    WorkoutAccessDenied,
    WorkoutIdentityMissingError,
)
from src.trainings.domain.models.training_day import TrainingDay
from src.trainings.domain.value_objects.day_order import DayOrder


@dataclass
class Workout:
    id: int | None
    user_id: UUID
    name: EntityTitle
    description: str | None
    public: bool
    training_days: list[TrainingDay]

    @classmethod
    def create(
        cls,
        user_id: UUID,
        name: EntityTitle,
        description: str | None = None,
        public: bool = False,
    ) -> "Workout":
        return cls(
            id=None,
            user_id=user_id,
            name=name,
            description=description,
            public=public,
            training_days=[],
        )

    def ensure_ownership(self, user_id: UUID) -> None:
        if self.user_id != user_id:
            raise WorkoutAccessDenied()

    def update(
        self,
        name: EntityTitle | None = None,
        description: str | None = None,
        public: bool | None = None,
    ) -> None:
        if name:
            self.name = name

        if description is not None:
            self.description = description

        if public is not None:
            self.public = public

    def _validate_day_order_uniqueness(self, day_order: int) -> None:
        for day in self.training_days:
            if day.day_order.value == day_order:
                raise TrainingDayOrderConflictError(day_order=day_order)

    def add_day(self, name: EntityTitle, day_order: DayOrder) -> None:
        if self.id is None:
            raise WorkoutIdentityMissingError()

        self._validate_day_order_uniqueness(day_order=day_order.value)

        day = TrainingDay(
            id=None,
            workout_id=self.id,
            name=name,
            day_order=day_order,
            day_exercises=[],
        )

        self.training_days.append(day)

    def find_day(self, day_id: int) -> TrainingDay:
        for day in self.training_days:
            if day.id == day_id:
                return day

        raise TrainingDayNotFoundError(day_id=day_id)

    def update_day(
        self,
        day_id: int,
        name: EntityTitle | None = None,
        day_order: DayOrder | None = None,
    ) -> None:
        day = self.find_day(day_id=day_id)

        if name is not None:
            day.name = name

        if day_order is not None:
            if day.day_order == day_order:
                return

            self._validate_day_order_uniqueness(day_order=day_order.value)

            day.day_order = day_order

    def delete_day(self, day_id: int) -> None:
        day = self.find_day(day_id=day_id)
        self.training_days.remove(day)
