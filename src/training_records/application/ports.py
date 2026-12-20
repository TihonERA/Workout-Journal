from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.training_records.domain.models.training_record import TrainingRecord


class ITrainingRecordRepository(Protocol):
    async def create(self, training_record: TrainingRecord) -> None: ...


class IUnitOfWorkTrainingRecordCreater(IUnitOfWork, Protocol):
    @property
    def tr_record_repo(self) -> ITrainingRecordRepository: ...
