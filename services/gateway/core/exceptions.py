
# Base Gateway Exception
class GatewayError(Exception):
    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail

class GatewayServiceError(GatewayError):
    pass

class RequestDetailNotFoundError(GatewayError):
    pass