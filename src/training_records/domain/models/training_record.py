from dataclasses import dataclass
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
    created_at: TimeStamp
    exercise_records: list[ExerciseRecord]
