from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .work_access_grant import WorkAccessGrant

WorkAccessVisibility = typing.Union[
    typing.Literal["private", "groups", "org"], typing.Any
]

WorkAccessOrgAccess = typing.Union[typing.Literal["view", "edit"], typing.Any]


class WorkAccess(BaseModel):
    """WorkAccess

    :param visibility: `org`: everyone in the organization. `private` and `groups`: its creator and the members and groups in `grants`.
    :type visibility: WorkAccessVisibility
    :param org_access: What the organization may do while it is `org`.
    :type org_access: WorkAccessOrgAccess
    :param locked: The organization locked sharing: only someone who may change its settings can change it.
    :type locked: bool
    :param can_change: Whether you may change who sees it.
    :type can_change: bool
    :param grants: grants
    :type grants: List[WorkAccessGrant]
    """

    visibility: WorkAccessVisibility = Field(
        description="`org`: everyone in the organization. `private` and `groups`: its creator and the members and groups in `grants`."
    )
    org_access: WorkAccessOrgAccess = Field(
        validation_alias="orgAccess",
        serialization_alias="orgAccess",
        description="What the organization may do while it is `org`.",
    )
    locked: bool = Field(
        description="The organization locked sharing: only someone who may change its settings can change it."
    )
    can_change: bool = Field(
        validation_alias="canChange",
        serialization_alias="canChange",
        description="Whether you may change who sees it.",
    )
    grants: List[WorkAccessGrant]
