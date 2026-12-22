from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SessionSummaryVisibility = typing.Union[
    typing.Literal["private", "groups", "org"], typing.Any
]

SessionSummaryOrgAccess = typing.Union[typing.Literal["view", "edit"], typing.Any]

SessionSummaryCapability = typing.Union[
    typing.Literal["auto", "low", "medium", "high", "max"], typing.Any
]

SessionSummaryAutonomy = typing.Union[typing.Literal["ask", "auto"], typing.Any]


class SessionSummary(BaseModel):
    """SessionSummary

    :param id: id
    :type id: str
    :param organization_id: organization_id
    :type organization_id: str
    :param title: The first line of the first message.
    :type title: str
    :param visibility: Who sees the session: `org` is everyone in the organization; `private` and `groups` are its creator and whoever it is shared with (`GET /sessions/{id}/access`).
    :type visibility: SessionSummaryVisibility
    :param org_access: What the organization may do in an `org` session: `edit` (send, decide, stop) or only `view`.
    :type org_access: SessionSummaryOrgAccess
    :param target_repos: Repositories, each `owner/repo`, the session’s runs may change. Null uses the organization’s own selection.
    :type target_repos: List[str]
    :param capability: The capability tier the session’s runs start at, or `auto`. Null follows the organization’s preset.
    :type capability: SessionSummaryCapability
    :param autonomy: `ask`: every change the agent proposes waits for a member’s approval. `auto`: changes are made at once.
    :type autonomy: SessionSummaryAutonomy
    :param working: The agent is answering right now.
    :type working: bool
    :param turn_id: The answer being written now, while `working`; null otherwise. Name it when you stop the agent, so that a newer answer someone else started is not stopped instead.
    :type turn_id: str
    :param pending_approvals: Changes waiting for a member’s approval.
    :type pending_approvals: float
    :param created_by_user_id: created_by_user_id
    :type created_by_user_id: str
    :param created_by_name: The starting member’s name, or their email address without one.
    :type created_by_name: str
    :param created_at: created_at
    :type created_at: str
    :param updated_at: The last activity: lists are ordered by it, newest first.
    :type updated_at: str
    """

    id: str
    organization_id: str = Field(
        validation_alias="organizationId", serialization_alias="organizationId"
    )
    title: str = Field(description="The first line of the first message.")
    visibility: SessionSummaryVisibility = Field(
        description="Who sees the session: `org` is everyone in the organization; `private` and `groups` are its creator and whoever it is shared with (`GET /sessions/{id}/access`)."
    )
    org_access: SessionSummaryOrgAccess = Field(
        validation_alias="orgAccess",
        serialization_alias="orgAccess",
        description="What the organization may do in an `org` session: `edit` (send, decide, stop) or only `view`.",
    )
    target_repos: Optional[List[str]] = Field(
        validation_alias="targetRepos",
        serialization_alias="targetRepos",
        description="Repositories, each `owner/repo`, the session’s runs may change. Null uses the organization’s own selection.",
    )
    capability: Optional[SessionSummaryCapability] = Field(
        description="The capability tier the session’s runs start at, or `auto`. Null follows the organization’s preset."
    )
    autonomy: SessionSummaryAutonomy = Field(
        description="`ask`: every change the agent proposes waits for a member’s approval. `auto`: changes are made at once."
    )
    working: bool = Field(description="The agent is answering right now.")
    turn_id: Optional[str] = Field(
        validation_alias="turnId",
        serialization_alias="turnId",
        description="The answer being written now, while `working`; null otherwise. Name it when you stop the agent, so that a newer answer someone else started is not stopped instead.",
    )
    pending_approvals: float = Field(
        validation_alias="pendingApprovals",
        serialization_alias="pendingApprovals",
        description="Changes waiting for a member’s approval.",
    )
    created_by_user_id: str = Field(
        validation_alias="createdByUserId", serialization_alias="createdByUserId"
    )
    created_by_name: Optional[str] = Field(
        validation_alias="createdByName",
        serialization_alias="createdByName",
        description="The starting member’s name, or their email address without one.",
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    updated_at: str = Field(
        validation_alias="updatedAt",
        serialization_alias="updatedAt",
        description="The last activity: lists are ordered by it, newest first.",
    )
