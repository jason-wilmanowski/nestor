from services.gateway.schemas.part_inspection import InspectionRequest, InspectionResponse


class InspectionRequestValidation:

    def __init__(self, async_session):
        self.session = async_session


    async def validate_request(self, request: InspectionRequest) -> InspectionResponse:
        pass