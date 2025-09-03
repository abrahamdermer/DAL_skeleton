
class DalError(Exception):
    """Base class for DAL-related errors."""
    pass

class ConnectionError(DalError):
    """Raised when a connection cannot be established."""
    pass

class OperationError(DalError):
    """Raised when a CRUD operation fails."""
    pass
