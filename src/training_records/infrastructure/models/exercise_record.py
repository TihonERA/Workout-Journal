from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.shared.infrastructure.base import Base

if TYPE_CHECKING:
    from src.training_records.infrastructure.models.set_record import SetRecordModel
    from src.training_records.infrastructure.models.training_record import (
        TrainingRecordModel,
    )


class ExerciseRecordModel(Base):
    __tablename__ = "exercise_record"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    training_record_id: Mapped[UUID] = mapped_column(
        ForeignKey("training_record.id", ondelete="CASCADE"), index=True
    )
    exercise_id: Mapped[int] = mapped_column(
        ForeignKey("exercise.id", ondelete="RESTRICT")
    )
    exercise_order: Mapped[int] = mapped_column()

    training_record: Mapped[TrainingRecordModel] = relationship(
        back_populates="exercise_records"
    )
    set_records: Mapped[list[SetRecordModel]] = relationship(
        back_populates="exercise_record"
    )

    __table_args__ = (
        UniqueConstraint(
            "training_record_id",
            "exercise_order",
            name="uq_exercise_record_training_order",
        ),
        CheckConstraint("exercise_order > 0", name="ck_exercise_order_positivity"),
    )
