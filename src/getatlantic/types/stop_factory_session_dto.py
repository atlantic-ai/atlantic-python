from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StopFactorySessionDto(BaseModel):
    """StopFactorySessionDto

    :param turn_id: The answer to stop, the session’s `turnId` as you last read it. When that answer has ended and a newer one is running, nothing is stopped and the request is refused with `409`. Absent stops whatever is running., defaults to None
    :type turn_id: str, optional
    """

    turn_id: Optional[str] = Field(
        validation_alias="turnId",
        serialization_alias="turnId",
        default=None,
        description="The answer to stop, the session’s `turnId` as you last read it. When that answer has ended and a newer one is running, nothing is stopped and the request is refused with `409`. Absent stops whatever is running.",
    )
