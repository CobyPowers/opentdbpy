class OpenTDBException(Exception):
    pass


class APIError(OpenTDBException):
    pass


class CategoryError(OpenTDBException):
    pass


class ConnectionError(OpenTDBException):
    pass


class HTTPError(OpenTDBException):
    pass


class ResponseError(OpenTDBException):
    pass
