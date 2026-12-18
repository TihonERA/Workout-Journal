from dataclasses import dataclass
from typing import Self
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.domain.models.exercise_record import ExerciseRecord
from src.training_records.domain.value_objects.time_stamp import TimeStamp


@dataclass
class TrainingRecord:
    id: UUID
    user_id: UUID
    workout_id: int | None
    day_id: int | None
    name: EntityTitle
    started_at: TimeStamp
    finished_at: TimeStamp
    created_at: TimeStamp | None
    exercise_records: list[ExerciseRecord]

    @classmethod
    def create(
        cls,
        id: UUID,
        user_id: UUID,
        workout_id: int | None,
        day_id: int | None,
        name: EntityTitle,
        started_at: TimeStamp,
        finished_at: TimeStamp,
    ) -> Self:
        if finished_at.value < started_at.value:
            raise

        return cls(
            id=id,
            user_id=user_id,
            workout_id=workout_id,
            day_id=day_id,
            name=name,
            started_at=started_at,
            finished_at=finished_at,
            created_at=None,
            exercise_records=[],
        )
