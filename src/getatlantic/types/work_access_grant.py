from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

WorkAccessGrantPrincipalType = typing.Union[typing.Literal["user", "group"], typing.Any]

WorkAccessGrantAccess = typing.Union[typing.Literal["view", "edit"], typing.Any]


class WorkAccessGrant(BaseModel):
    """WorkAccessGrant

    :param principal_type: principal_type
    :type principal_type: WorkAccessGrantPrincipalType
    :param principal_id: principal_id
    :type principal_id: str
    :param name: The member's name or email address, or the group's name. Null when it is no longer known.
    :type name: str
    :param access: access
    :type access: WorkAccessGrantAccess
    """

    principal_type: WorkAccessGrantPrincipalType = Field(
        validation_alias="principalType", serialization_alias="principalType"
    )
    principal_id: str = Field(
        validation_alias="principalId", serialization_alias="principalId"
    )
    name: Optional[str] = Field(
        description="The member's name or email address, or the group's name. Null when it is no longer known."
    )
    access: WorkAccessGrantAccess
