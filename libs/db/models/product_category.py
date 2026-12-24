import uuid

from libs.db.db_config import Base
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column



class Batch(Base):

    __tablename__ = 'batch'

    id : Mapped[uuid.UUID] = mapped_column(default=uuid.uuid4, primary_key=True, nullable=False)
    name : Mapped[str] = mapped_column(nullable=False)
    active_model_id : Mapped[uuid.UUID] = mapped_column(ForeignKey('model.id'))
