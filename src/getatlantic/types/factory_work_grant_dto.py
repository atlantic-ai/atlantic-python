from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

FactoryWorkGrantDtoPrincipalType = typing.Union[
    typing.Literal["user", "group"], typing.Any
]

FactoryWorkGrantDtoAccess = typing.Union[typing.Literal["view", "edit"], typing.Any]


class FactoryWorkGrantDto(BaseModel):
    """FactoryWorkGrantDto

    :param principal_type: principal_type
    :type principal_type: FactoryWorkGrantDtoPrincipalType
    :param principal_id: The member's user id, or the group's id.
    :type principal_id: str
    :param access: `view` reads it; `edit` also acts on it.
    :type access: FactoryWorkGrantDtoAccess
    """

    principal_type: FactoryWorkGrantDtoPrincipalType = Field(
        validation_alias="principalType", serialization_alias="principalType"
    )
    principal_id: str = Field(
        validation_alias="principalId",
        serialization_alias="principalId",
        description="The member's user id, or the group's id.",
    )
    access: FactoryWorkGrantDtoAccess = Field(
        description="`view` reads it; `edit` also acts on it."
    )
