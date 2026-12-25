from datetime import datetime
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.constants import DEFAULT_NAME_TEXT
from src.tests.unit.training_records.constants import (
    DEFAULT_FINISHED_AT,
    DEFAULT_ID,
    DEFAULT_STARTED_AT,
    DEFAULT_USER_ID,
)
from src.tests.unit.training_records.factories import make_performed_exercise
from src.tests.unit.training_records.fakes.fake_training_record_repository import (
    FakeTrainingRecordRepository,
)
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp


class PersistentTrainingRecordFactory:
    def __init__(self, tr_record_repo: FakeTrainingRecordRepository) -> None:
        self._repo = tr_record_repo

    async def create_standalone(
        self,
        id: UUID = DEFAULT_ID,
        user_id: UUID = DEFAULT_USER_ID,
        name: str = DEFAULT_NAME_TEXT,
        started_at: datetime = DEFAULT_STARTED_AT,
        finished_at: datetime = DEFAULT_FINISHED_AT,
        performed_exercises: list[PerformedExercise] | None = None,
    ) -> TrainingRecord:
        training_record = TrainingRecord.create_standalone(
            id=id,
            user_id=user_id,
            name=EntityTitle(value=name),
            period=TimePeriod(
                started_at=TimeStamp(value=started_at),
                finished_at=TimeStamp(value=finished_at),
            ),
            performed_exercises=performed_exercises or [make_performed_exercise()],
        )

        await self._repo.create(training_record=training_record)

        return training_record
