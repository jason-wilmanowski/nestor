from datetime import datetime
import uuid

from libs.db.db_config import Base
from sqlalchemy import ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column
from libs.db.enums import BatchStatus



class Batch(Base):

    __tablename__ = 'batch'

    id : Mapped[uuid.UUID] = mapped_column(default=uuid.uuid4, primary_key=True, nullable=False)
    product_category_id : Mapped[uuid.UUID] = mapped_column(ForeignKey('product_category.id'), nullable=False)
    name : Mapped[str] = mapped_column(nullable=False)
    external_name : Mapped[str | None] = mapped_column()
    planned_quantity : Mapped[int] = mapped_column(nullable=False)
    removed_quantity : Mapped[int | None] = mapped_column()
    batch_status : Mapped[BatchStatus] = mapped_column(Enum(BatchStatus), default=BatchStatus.PENDING, nullable=False)
    started_at : Mapped[datetime | None ] = mapped_column()
    finished_at : Mapped[datetime | None ] = mapped_column()