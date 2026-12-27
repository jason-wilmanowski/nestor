
# Base Gateway Exception
class GatewayError(Exception):
    pass

class GatewayServiceError(GatewayError):
    pass

class RequestDetailNotFoundError(GatewayError):
    pass