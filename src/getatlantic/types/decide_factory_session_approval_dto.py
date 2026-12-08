from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DecideFactorySessionApprovalDtoDecision = typing.Union[
    typing.Literal["approve", "decline"], typing.Any
]


class DecideFactorySessionApprovalDto(BaseModel):
    """DecideFactorySessionApprovalDto

    :param decision: `approve` makes the change; `decline` leaves it undone.
    :type decision: DecideFactorySessionApprovalDtoDecision
    """

    decision: DecideFactorySessionApprovalDtoDecision = Field(
        description="`approve` makes the change; `decline` leaves it undone."
    )
