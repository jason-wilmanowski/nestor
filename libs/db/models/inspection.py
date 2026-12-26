from datetime import datetime
import uuid

from libs.db.models.db_config import Base
from sqlalchemy import ForeignKey, Enum, func, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from libs.db.enums import InspectionResult, InspectionStatus


class Inspection(Base):
    __tablename__ = 'inspection'

    id : Mapped[uuid.UUID] = mapped_column(default=uuid.uuid4, primary_key=True)
    batch_id : Mapped[uuid.UUID] = mapped_column(ForeignKey("batch.id"))
    ml_model_id : Mapped[uuid.UUID] = mapped_column(ForeignKey("ml_model.id"))
    part_number : Mapped[int] = mapped_column()
    serial_number : Mapped[str | None] = mapped_column()
    station : Mapped[str | None] = mapped_column()
    nest : Mapped[int | None] = mapped_column()
    inspection_status : Mapped[InspectionStatus] = mapped_column(Enum(InspectionStatus))
    inspection_result : Mapped[InspectionResult] = mapped_column(Enum(InspectionResult))
    score : Mapped[float] = mapped_column()
    error_code : Mapped[int | None] = mapped_column()
    image_uri : Mapped[str] = mapped_column()
    heatmap_uri : Mapped[str | None] = mapped_column()
    processed_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())