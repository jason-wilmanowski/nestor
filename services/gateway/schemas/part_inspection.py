import uuid
from pydantic import BaseModel
from fastapi import UploadFile


class InspectionRequest(BaseModel):
    batch_id: uuid.UUID
    product_category_id: uuid.UUID
    part_number: int
    serial_number: str | None = None
    station: str | None = None
    nest: int | None = None
    image: UploadFile

class InspectionResponse(BaseModel):
    batch_id: str
    product_category_id: str
    part_number: int
    is_ok: bool
