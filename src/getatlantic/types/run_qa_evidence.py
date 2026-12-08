from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class RunQaEvidence(BaseModel):
    """RunQaEvidence

    :param kind: What the proof is, such as `http`, `browser`, `video`, `screenshot`, `log` or `device`.
    :type kind: str
    :param label: label
    :type label: str
    :param url: url, defaults to None
    :type url: str, optional
    :param status: For an HTTP request: the status it answered with., defaults to None
    :type status: float, optional
    :param duration_ms: duration_ms, defaults to None
    :type duration_ms: float, optional
    """

    kind: str = Field(
        description="What the proof is, such as `http`, `browser`, `video`, `screenshot`, `log` or `device`."
    )
    label: str
    url: Optional[str] = Field(default=None)
    status: Optional[float] = Field(
        default=None, description="For an HTTP request: the status it answered with."
    )
    duration_ms: Optional[float] = Field(
        validation_alias="durationMs", serialization_alias="durationMs", default=None
    )
