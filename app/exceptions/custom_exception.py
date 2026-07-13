class AssetTagExistsException(Exception):
    pass


class SerialNumberExistsException(Exception):
    pass


class UserAlreadyExistsException(Exception):
    pass


class InvalidCredentialsException(Exception):
    pass


class AssetNotFoundException(Exception):
    pass


class RequestNotFoundException(Exception):
    pass


class UserNotFoundException(Exception):
    pass


class UnauthorizedException(Exception):
    pass


class ForbiddenException(Exception):
    pass


class ClosedRequestException(Exception):
    pass


class InvalidSupportException(Exception):
    pass