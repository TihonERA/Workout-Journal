from dataclasses import dataclass
from uuid import UUID

from src.training_records.domain.models.set_record import SetRecord


@dataclass
class ExerciseRecord:
    id: int | None
    training_record_id: UUID
    exercise_id: int | None
    exercise_order: int
    sets: list[SetRecord]
