from dataclasses import dataclass

from src.training_records.domain.value_objects.reps import Reps
from src.training_records.domain.value_objects.set_number import SetNumber
from src.training_records.domain.value_objects.time_for_set_in_seconds import (
    TimeForSetInSeconds,
)
from src.training_records.domain.value_objects.weight import Weight


@dataclass
class SetRecord:
    set_number: SetNumber
    reps: Reps | None = None
    weight: Weight | None = None
    time_for_set_in_seconds: TimeForSetInSeconds | None = None
