from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UpdateFactoryWorkAccessDtoVisibility = typing.Union[
    typing.Literal["private", "groups", "org"], typing.Any
]

UpdateFactoryWorkAccessDtoOrgAccess = typing.Union[
    typing.Literal["view", "edit"], typing.Any
]


class UpdateFactoryWorkAccessDto(BaseModel):
    """UpdateFactoryWorkAccessDto

    :param visibility: `org`: everyone in the organization sees it. `private`: only its creator and the people and groups it is shared with. `groups`: the same, meant for sharing with groups., defaults to None
    :type visibility: UpdateFactoryWorkAccessDtoVisibility, optional
    :param org_access: What the organization may do while the visibility is `org`: `edit` (act on it) or `view` (only read it)., defaults to None
    :type org_access: UpdateFactoryWorkAccessDtoOrgAccess, optional
    """

    visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = Field(
        default=None,
        description="`org`: everyone in the organization sees it. `private`: only its creator and the people and groups it is shared with. `groups`: the same, meant for sharing with groups.",
    )
    org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = Field(
        validation_alias="orgAccess",
        serialization_alias="orgAccess",
        default=None,
        description="What the organization may do while the visibility is `org`: `edit` (act on it) or `view` (only read it).",
    )
