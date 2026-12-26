from datetime import datetime
import uuid
from typing import Any

from sqlalchemy import DateTime, func

from libs.db.models.db_config import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import JSONB


class Outbox(Base):

    __tablename__ = 'outbox'

    id : Mapped[uuid.UUID] = mapped_column(primary_key=True)
    event_type : Mapped[str] = mapped_column()
    payload : Mapped[dict[str, Any]] = mapped_column(JSONB)
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    published_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


