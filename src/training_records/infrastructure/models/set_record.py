from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.shared.infrastructure.base import Base

if TYPE_CHECKING:
    from src.training_records.infrastructure.models.exercise_record import (
        ExerciseRecordModel,
    )


class SetRecordModel(Base):
    __tablename__ = "set_record"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    exercise_record_id = mapped_column(
        ForeignKey("exercise_record.id", ondelete="CASCADE"), index=True
    )
    set_number: Mapped[int] = mapped_column()
    reps: Mapped[int | None] = mapped_column()
    weight: Mapped[float | None] = mapped_column()
    time_for_set_in_seconds: Mapped[int | None] = mapped_column()

    exercise_record: Mapped[ExerciseRecordModel] = relationship(
        back_populates="set_records"
    )

    __table_args__ = (
        UniqueConstraint(
            "exercise_record_id", "set_number", name="uq_exercise_record_set_number"
        ),
        CheckConstraint("set_number > 0", name="ck_set_number_positivity"),
        CheckConstraint("reps > 0", name="ck_reps_positivity"),
        CheckConstraint("weight > 0", name="ck_weight_positivity"),
        CheckConstraint(
            "time_for_set_in_seconds > 0", name="ck_time_for_set_in_seconds_posivity"
        ),
    )
