from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.training_records.domain.models.training_record import TrainingRecord


class ITrainingRecordRepositoryCreator(Protocol):
    async def create(self, training_record: TrainingRecord) -> None: ...


class IUnitOfWorkTrainingRecordCreator(IUnitOfWork, Protocol):
    @property
    def tr_record_repo(self) -> ITrainingRecordRepositoryCreator: ...
