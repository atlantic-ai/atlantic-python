from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

RerunRunDtoCapability = typing.Union[
    typing.Literal["auto", "low", "medium", "high", "max"], typing.Any
]


class RerunRunDto(BaseModel):
    """RerunRunDto

    :param stream_id: A UUID v4 you generate for the new run.
    :type stream_id: str
    :param capability: Capability tier for the new run, or `auto`. Defaults to the organization's setting, not the tier of the run being repeated., defaults to None
    :type capability: RerunRunDtoCapability, optional
    """

    stream_id: str = Field(
        validation_alias="streamId",
        serialization_alias="streamId",
        description="A UUID v4 you generate for the new run.",
    )
    capability: Optional[RerunRunDtoCapability] = Field(
        default=None,
        description="Capability tier for the new run, or `auto`. Defaults to the organization's setting, not the tier of the run being repeated.",
    )
