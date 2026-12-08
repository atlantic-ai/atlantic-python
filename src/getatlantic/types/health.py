from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class Health(BaseModel):
    """Health

    :param status: status
    :type status: str
    :param service: service
    :type service: str
    :param release: The commit the API was released from., defaults to None
    :type release: str, optional
    :param uptime: Seconds since this API process started.
    :type uptime: float
    :param timestamp: timestamp
    :type timestamp: str
    """

    status: str
    service: str
    release: Optional[str] = Field(
        default=None, description="The commit the API was released from."
    )
    uptime: float = Field(description="Seconds since this API process started.")
    timestamp: str
