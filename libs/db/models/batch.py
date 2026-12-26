from datetime import datetime
import uuid

from libs.db.models.db_config import Base
from sqlalchemy import ForeignKey, Enum, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from libs.db.enums import BatchStatus



class Batch(Base):

    __tablename__ = 'batch'

    id : Mapped[uuid.UUID] = mapped_column(default=uuid.uuid4, primary_key=True)
    product_category_id : Mapped[uuid.UUID] = mapped_column(ForeignKey('product_category.id'))
    name : Mapped[str] = mapped_column()
    external_name : Mapped[str | None] = mapped_column()
    planned_quantity : Mapped[int] = mapped_column()
    removed_quantity : Mapped[int | None] = mapped_column()
    batch_status : Mapped[BatchStatus] = mapped_column(Enum(BatchStatus), default=BatchStatus.PENDING)
    started_at : Mapped[datetime | None ] = mapped_column(DateTime(timezone=True))
    finished_at : Mapped[datetime | None ] = mapped_column(DateTime(timezone=True))