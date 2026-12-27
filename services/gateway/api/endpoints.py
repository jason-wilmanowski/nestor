from fastapi import APIRouter, Depends, HTTPException

from services.gateway.schemas.part_inspection import InspectionResponse, InspectionRequest
from services.gateway.core.session import get_db_session
from services.gateway.gateway_services.request_validation import InspectionRequestValidation
from services.gateway.core.exceptions import GatewayError

router = APIRouter(prefix="/inspection")

@router.post("", response_model=InspectionResponse)
async def inspection_request(request: InspectionRequest, async_session = Depends(get_db_session)):

    gateway_service = InspectionRequestValidation(async_session)
    try:
        result = await gateway_service.validate_request(request)
    except GatewayError as error:
        raise HTTPException(status_code=error.status_code, detail=error.detail)

    return result