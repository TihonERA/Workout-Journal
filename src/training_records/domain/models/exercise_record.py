from dataclasses import dataclass

from src.training_records.domain.models.set_record import SetRecord


@dataclass
class ExerciseRecord:
    exercise_id: int | None
    exercise_order: int
    sets: list[SetRecord]
