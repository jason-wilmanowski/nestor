import uuid

from libs.db.models.db_config import Base
from sqlalchemy.orm import Mapped, mapped_column



class ProductCategory(Base):

    __tablename__ = 'product_category'

    id : Mapped[uuid.UUID] = mapped_column(default=uuid.uuid4, primary_key=True)
    name : Mapped[str] = mapped_column()