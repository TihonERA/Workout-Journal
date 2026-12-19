from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.application.dto import (
    CreateStandaloneTrainingRecordCommand,
)
from src.training_records.application.mappers.performed_exercise_mapper import (
    PerformedExerciseMapper,
)
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp


class ITrainingRecordCreater(Protocol):
    async def create(self, training_record: TrainingRecord) -> TrainingRecord: ...


class IUnitOfWorkTrainingRecordCreater(IUnitOfWork, Protocol):
    @property
    def tr_record_repo(self) -> ITrainingRecordCreater: ...


class CreateStandaloneTrainingRecord:
    def __init__(self, unit_of_work: IUnitOfWorkTrainingRecordCreater) -> None:
        self._uow = unit_of_work

    async def __call__(
        self, command: CreateStandaloneTrainingRecordCommand
    ) -> TrainingRecord:
        training_record = TrainingRecord.create_standalone(
            id=command.id,
            user_id=command.user_id,
            name=EntityTitle(value=command.name),
            period=TimePeriod(
                started_at=TimeStamp(value=command.started_at),
                finished_at=TimeStamp(value=command.finished_at),
            ),
            performed_exercises=PerformedExerciseMapper.to_domain(
                performed_exercise_inputs=command.performed_exercises
            ),
        )

        async with self._uow:
            training_record = await self._uow.tr_record_repo.create(
                training_record=training_record
            )

            await self._uow.commit()

        return training_record
