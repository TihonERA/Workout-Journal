from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.domain.models.exercise_record import ExerciseRecord


@dataclass
class TrainingRecord:
    id: UUID
    user_id: UUID
    workout_id: int | None
    day_id: int | None
    name: EntityTitle
    started_at: datetime
    finished_at: datetime
    created_at: datetime
    exercise_records: list[ExerciseRecord]
