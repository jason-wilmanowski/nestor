from datetime import datetime
import uuid

from libs.db.models.db_config import Base
from sqlalchemy import ForeignKey, Enum, func, DateTime, UniqueConstraint, Index, text
from sqlalchemy.orm import Mapped, mapped_column
from libs.db.enums import ModelType



class MLModel(Base):

    __tablename__ = 'ml_model'

    id : Mapped[uuid.UUID] = mapped_column(default=uuid.uuid4, primary_key=True)
    product_category_id : Mapped[uuid.UUID] = mapped_column(ForeignKey('product_category.id'))
    name : Mapped[str] = mapped_column()
    version : Mapped[float] = mapped_column(default = 1.0)
    is_active: Mapped[bool] = mapped_column(default=False)
    artifact_uri : Mapped[str] = mapped_column()
    model_type : Mapped[ModelType] = mapped_column(Enum(ModelType))
    threshold : Mapped[float] = mapped_column()
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    __table_args__ = (
        UniqueConstraint("product_category_id", "version"),
        Index(
            "uq_model_one_active_per_category",
            "product_category_id",
            unique=True,
            postgresql_where=text("is_active"),
        ),
    )