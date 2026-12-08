from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_error import BaseError
from .utils.base_model import BaseModel

# Union type for ErrorMessage
# Pydantic will attempt to validate against each type in order
ErrorMessage = Union[str, List[str]]
# TypeAdapter for runtime validation of ErrorMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ErrorMessage_adapter = TypeAdapter(ErrorMessage)


# Pydantic validation model for Error
class ErrorData(BaseModel):
    """Error

    :param status_code: status_code
    :type status_code: int
    :param message: message
    :type message: ErrorMessage
    :param error: error, defaults to None
    :type error: str, optional
    """

    status_code: int = Field(
        validation_alias="statusCode", serialization_alias="statusCode"
    )
    message: ErrorMessage
    error: Optional[str] = Field(default=None)


# Error exception class
class Error(BaseError):
    """Error

    :param status_code: status_code
    :type status_code: int
    :param message: message
    :type message: ErrorMessage
    :param error: error, defaults to None
    :type error: str, optional
    """

    _model_class = ErrorData
