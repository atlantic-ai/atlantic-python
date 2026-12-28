from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .run_pull_request import RunPullRequest

RunListItemStatus = typing.Union[
    typing.Literal[
        "queued",
        "running",
        "succeeded",
        "partial",
        "failed",
        "cancelled",
        "duplicate",
        "proposed",
        "rejected",
        "expired",
        "nothing_to_do",
    ],
    typing.Any,
]

RunListItemPrOutcome = typing.Union[typing.Literal["merged", "closed"], typing.Any]

RunListItemQaVerdict = typing.Union[
    typing.Literal["pass", "fail", "inconclusive", "error", "skipped"], typing.Any
]

RunListItemVisibility = typing.Union[
    typing.Literal["private", "groups", "org"], typing.Any
]

RunListItemOrgAccess = typing.Union[typing.Literal["view", "edit"], typing.Any]


class RunListItem(BaseModel):
    """RunListItem

    :param target_repos: Single target when unambiguous, otherwise empty.
    :type target_repos: List[str]
    :param determined_repos: Repositories selected by routing, when available.
    :type determined_repos: List[str]
    :param id: id
    :type id: str
    :param title: title
    :type title: str
    :param problem_summary: problem_summary
    :type problem_summary: str
    :param summary: summary
    :type summary: str
    :param status: status
    :type status: RunListItemStatus
    :param stage: stage
    :type stage: str
    :param pr_outcome: pr_outcome
    :type pr_outcome: RunListItemPrOutcome
    :param qa_verdict: qa_verdict
    :type qa_verdict: RunListItemQaVerdict
    :param prs_by_repo: Pull requests keyed by `owner/repo`.
    :type prs_by_repo: Dict[str, RunPullRequest]
    :param pull_request_number: pull_request_number
    :type pull_request_number: float
    :param created_at: created_at
    :type created_at: str
    :param visibility: Who sees the run: `org` is everyone in the organization; `private` and `groups` are its creator and whoever it is shared with.
    :type visibility: RunListItemVisibility
    :param org_access: What the organization may do with an `org` run.
    :type org_access: RunListItemOrgAccess
    """

    target_repos: List[str] = Field(
        validation_alias="targetRepos",
        serialization_alias="targetRepos",
        description="Single target when unambiguous, otherwise empty.",
    )
    determined_repos: Optional[List[str]] = Field(
        validation_alias="determinedRepos",
        serialization_alias="determinedRepos",
        description="Repositories selected by routing, when available.",
    )
    id: str
    title: Optional[str]
    problem_summary: Optional[str] = Field(
        validation_alias="problemSummary", serialization_alias="problemSummary"
    )
    summary: Optional[str]
    status: RunListItemStatus
    stage: str
    pr_outcome: Optional[RunListItemPrOutcome] = Field(
        validation_alias="prOutcome", serialization_alias="prOutcome"
    )
    qa_verdict: Optional[RunListItemQaVerdict] = Field(
        validation_alias="qaVerdict", serialization_alias="qaVerdict"
    )
    prs_by_repo: Dict[str, RunPullRequest] = Field(
        validation_alias="prsByRepo",
        serialization_alias="prsByRepo",
        description="Pull requests keyed by `owner/repo`.",
    )
    pull_request_number: Optional[float] = Field(
        validation_alias="pullRequestNumber", serialization_alias="pullRequestNumber"
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    visibility: RunListItemVisibility = Field(
        description="Who sees the run: `org` is everyone in the organization; `private` and `groups` are its creator and whoever it is shared with."
    )
    org_access: RunListItemOrgAccess = Field(
        validation_alias="orgAccess",
        serialization_alias="orgAccess",
        description="What the organization may do with an `org` run.",
    )
