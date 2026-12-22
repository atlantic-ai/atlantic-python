from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .run_trigger import RunTrigger
from .run_pull_request import RunPullRequest
from .run_remedy import RunRemedy
from .run_pushed_branch import RunPushedBranch

RunDetailStatus = typing.Union[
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

RunDetailCapability = typing.Union[
    typing.Literal["auto", "low", "medium", "high", "max"], typing.Any
]

RunDetailPrOutcome = typing.Union[typing.Literal["merged", "closed"], typing.Any]

RunDetailPreviewStatus = typing.Union[
    typing.Literal[
        "booting",
        "ready",
        "failed",
        "skipped",
        "torn_down",
        "expired",
        "stopped",
        "reclaimed",
    ],
    typing.Any,
]

RunDetailQaVerdict = typing.Union[
    typing.Literal["pass", "fail", "inconclusive", "error", "skipped"], typing.Any
]

RunDetailQaCoverageVerdict = typing.Union[
    typing.Literal["pass", "fail", "error", "not_ready"], typing.Any
]

RunDetailMobileQaVerdict = typing.Union[
    typing.Literal["pass", "fail", "error", "skipped"], typing.Any
]

RunDetailVisibility = typing.Union[
    typing.Literal["private", "groups", "org"], typing.Any
]

RunDetailOrgAccess = typing.Union[typing.Literal["view", "edit"], typing.Any]


class RunDetail(BaseModel):
    """RunDetail

    :param id: id
    :type id: str
    :param organization_id: organization_id
    :type organization_id: str
    :param status: `queued` and `running` are in progress; every other status is final. `succeeded`: the change passed its tests and its checks. `partial`: the run finished, but its change is not fully proven (a test failed or could not run, or a check was not clean). `duplicate`: another run was already working on the same problem. `nothing_to_do`: the run found no real problem to fix. `proposed`, `rejected` and `expired` appear only on old runs.
    :type status: RunDetailStatus
    :param stage: What the run is doing now, such as `patch`, `preview` or `qa`. Informational: new stages may appear.
    :type stage: str
    :param title: The run's short name. Null until the run has one.
    :type title: str
    :param problem_summary: The problem the run is fixing, in two sentences.
    :type problem_summary: str
    :param summary: The run's full account of the problem and its fix.
    :type summary: str
    :param target_repos: The repositories (`owner/repo`) the run may change.
    :type target_repos: List[str]
    :param determined_repos: The repositories the run decided the fix belongs in. Null until it has decided.
    :type determined_repos: List[str]
    :param capability: The capability tier the run was started with.
    :type capability: RunDetailCapability
    :param trigger: trigger
    :type trigger: RunTrigger
    :param issue_key: The issue identifier the run answers, such as `ENG-123`.
    :type issue_key: str
    :param session_id: The session that started the run, if one did.
    :type session_id: str
    :param prs_by_repo: One pull request for each repository the run changed, keyed by `owner/repo`.
    :type prs_by_repo: Dict[str, RunPullRequest]
    :param pull_request_url: The run's first pull request.
    :type pull_request_url: str
    :param pull_request_number: pull_request_number
    :type pull_request_number: float
    :param pr_outcome: How the pull requests ended once all of them have. Null while any is open.
    :type pr_outcome: RunDetailPrOutcome
    :param preview_url: The address of the running preview of the change.
    :type preview_url: str
    :param preview_status: `stopped` and `reclaimed` previews can be started again; `torn_down` and `expired` ones are gone.
    :type preview_status: RunDetailPreviewStatus
    :param qa_verdict: What the browser test of the preview found. Null when it never ran.
    :type qa_verdict: RunDetailQaVerdict
    :param qa_summary: The browser test's verdict in one sentence.
    :type qa_summary: str
    :param qa_review_url: The review the verdict was posted as, on the pull request.
    :type qa_review_url: str
    :param qa_coverage_verdict: Whether every required test scenario passed on the final commit. See `GET /runs/{id}/qa-coverage`.
    :type qa_coverage_verdict: RunDetailQaCoverageVerdict
    :param qa_coverage_summary: qa_coverage_summary
    :type qa_coverage_summary: str
    :param qa_coverage_required: Required test scenarios.
    :type qa_coverage_required: float
    :param qa_coverage_passed: Required test scenarios that passed.
    :type qa_coverage_passed: float
    :param mobile_qa_verdict: What the mobile app test found. Null when the repository is not a mobile app.
    :type mobile_qa_verdict: RunDetailMobileQaVerdict
    :param mobile_qa_summary: mobile_qa_summary
    :type mobile_qa_summary: str
    :param tokens_used: Tokens the run has used so far.
    :type tokens_used: float
    :param error: Why the run ended without finishing, when it did.
    :type error: str
    :param started_at: started_at
    :type started_at: str
    :param finished_at: finished_at
    :type finished_at: str
    :param visibility: Who sees the run: `org` is everyone in the organization; `private` and `groups` are its creator and whoever it is shared with (`GET /runs/{id}/access`).
    :type visibility: RunDetailVisibility
    :param org_access: What the organization may do with an `org` run.
    :type org_access: RunDetailOrgAccess
    :param created_at: created_at
    :type created_at: str
    :param updated_at: updated_at
    :type updated_at: str
    :param worker_recovery_id: Opaque identifier of the latest worker recovery. Null until the first recovery. Scheduled retries leave it unchanged.
    :type worker_recovery_id: str
    :param remedy: remedy
    :type remedy: RunRemedy
    :param cost_usd: What the run was charged, in US dollars. Null when it was not charged: runs that open no pull request are not.
    :type cost_usd: float
    :param charged: Whether the run was charged.
    :type charged: bool
    :param rerun_of: The run this one repeats, when it is a rerun.
    :type rerun_of: str
    :param pushed_branches: Branches the run pushed, so the work of a run that failed is still reachable.
    :type pushed_branches: List[RunPushedBranch]
    :param can_edit: Whether you may act on the run: rerun, cancel, ask for fixes, boot or share its preview.
    :type can_edit: bool
    """

    id: str
    organization_id: str = Field(
        validation_alias="organizationId", serialization_alias="organizationId"
    )
    status: RunDetailStatus = Field(
        description="`queued` and `running` are in progress; every other status is final. `succeeded`: the change passed its tests and its checks. `partial`: the run finished, but its change is not fully proven (a test failed or could not run, or a check was not clean). `duplicate`: another run was already working on the same problem. `nothing_to_do`: the run found no real problem to fix. `proposed`, `rejected` and `expired` appear only on old runs."
    )
    stage: str = Field(
        description="What the run is doing now, such as `patch`, `preview` or `qa`. Informational: new stages may appear."
    )
    title: Optional[str] = Field(
        description="The run's short name. Null until the run has one."
    )
    problem_summary: Optional[str] = Field(
        validation_alias="problemSummary",
        serialization_alias="problemSummary",
        description="The problem the run is fixing, in two sentences.",
    )
    summary: Optional[str] = Field(
        description="The run's full account of the problem and its fix."
    )
    target_repos: List[str] = Field(
        validation_alias="targetRepos",
        serialization_alias="targetRepos",
        description="The repositories (`owner/repo`) the run may change.",
    )
    determined_repos: Optional[List[str]] = Field(
        validation_alias="determinedRepos",
        serialization_alias="determinedRepos",
        description="The repositories the run decided the fix belongs in. Null until it has decided.",
    )
    capability: Optional[RunDetailCapability] = Field(
        description="The capability tier the run was started with."
    )
    trigger: RunTrigger
    issue_key: Optional[str] = Field(
        validation_alias="issueKey",
        serialization_alias="issueKey",
        description="The issue identifier the run answers, such as `ENG-123`.",
    )
    session_id: Optional[str] = Field(
        validation_alias="sessionId",
        serialization_alias="sessionId",
        description="The session that started the run, if one did.",
    )
    prs_by_repo: Dict[str, RunPullRequest] = Field(
        validation_alias="prsByRepo",
        serialization_alias="prsByRepo",
        description="One pull request for each repository the run changed, keyed by `owner/repo`.",
    )
    pull_request_url: Optional[str] = Field(
        validation_alias="pullRequestUrl",
        serialization_alias="pullRequestUrl",
        description="The run's first pull request.",
    )
    pull_request_number: Optional[float] = Field(
        validation_alias="pullRequestNumber", serialization_alias="pullRequestNumber"
    )
    pr_outcome: Optional[RunDetailPrOutcome] = Field(
        validation_alias="prOutcome",
        serialization_alias="prOutcome",
        description="How the pull requests ended once all of them have. Null while any is open.",
    )
    preview_url: Optional[str] = Field(
        validation_alias="previewUrl",
        serialization_alias="previewUrl",
        description="The address of the running preview of the change.",
    )
    preview_status: Optional[RunDetailPreviewStatus] = Field(
        validation_alias="previewStatus",
        serialization_alias="previewStatus",
        description="`stopped` and `reclaimed` previews can be started again; `torn_down` and `expired` ones are gone.",
    )
    qa_verdict: Optional[RunDetailQaVerdict] = Field(
        validation_alias="qaVerdict",
        serialization_alias="qaVerdict",
        description="What the browser test of the preview found. Null when it never ran.",
    )
    qa_summary: Optional[str] = Field(
        validation_alias="qaSummary",
        serialization_alias="qaSummary",
        description="The browser test's verdict in one sentence.",
    )
    qa_review_url: Optional[str] = Field(
        validation_alias="qaReviewUrl",
        serialization_alias="qaReviewUrl",
        description="The review the verdict was posted as, on the pull request.",
    )
    qa_coverage_verdict: Optional[RunDetailQaCoverageVerdict] = Field(
        validation_alias="qaCoverageVerdict",
        serialization_alias="qaCoverageVerdict",
        description="Whether every required test scenario passed on the final commit. See `GET /runs/{id}/qa-coverage`.",
    )
    qa_coverage_summary: Optional[str] = Field(
        validation_alias="qaCoverageSummary", serialization_alias="qaCoverageSummary"
    )
    qa_coverage_required: float = Field(
        validation_alias="qaCoverageRequired",
        serialization_alias="qaCoverageRequired",
        description="Required test scenarios.",
    )
    qa_coverage_passed: float = Field(
        validation_alias="qaCoveragePassed",
        serialization_alias="qaCoveragePassed",
        description="Required test scenarios that passed.",
    )
    mobile_qa_verdict: Optional[RunDetailMobileQaVerdict] = Field(
        validation_alias="mobileQaVerdict",
        serialization_alias="mobileQaVerdict",
        description="What the mobile app test found. Null when the repository is not a mobile app.",
    )
    mobile_qa_summary: Optional[str] = Field(
        validation_alias="mobileQaSummary", serialization_alias="mobileQaSummary"
    )
    tokens_used: float = Field(
        validation_alias="tokensUsed",
        serialization_alias="tokensUsed",
        description="Tokens the run has used so far.",
    )
    error: Optional[str] = Field(
        description="Why the run ended without finishing, when it did."
    )
    started_at: Optional[str] = Field(
        validation_alias="startedAt", serialization_alias="startedAt"
    )
    finished_at: Optional[str] = Field(
        validation_alias="finishedAt", serialization_alias="finishedAt"
    )
    visibility: RunDetailVisibility = Field(
        description="Who sees the run: `org` is everyone in the organization; `private` and `groups` are its creator and whoever it is shared with (`GET /runs/{id}/access`)."
    )
    org_access: RunDetailOrgAccess = Field(
        validation_alias="orgAccess",
        serialization_alias="orgAccess",
        description="What the organization may do with an `org` run.",
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    updated_at: str = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
    worker_recovery_id: Optional[str] = Field(
        validation_alias="workerRecoveryId",
        serialization_alias="workerRecoveryId",
        description="Opaque identifier of the latest worker recovery. Null until the first recovery. Scheduled retries leave it unchanged.",
    )
    remedy: Optional[RunRemedy]
    cost_usd: Optional[float] = Field(
        validation_alias="costUsd",
        serialization_alias="costUsd",
        description="What the run was charged, in US dollars. Null when it was not charged: runs that open no pull request are not.",
    )
    charged: bool = Field(description="Whether the run was charged.")
    rerun_of: Optional[str] = Field(
        validation_alias="rerunOf",
        serialization_alias="rerunOf",
        description="The run this one repeats, when it is a rerun.",
    )
    pushed_branches: List[RunPushedBranch] = Field(
        validation_alias="pushedBranches",
        serialization_alias="pushedBranches",
        description="Branches the run pushed, so the work of a run that failed is still reachable.",
    )
    can_edit: bool = Field(
        validation_alias="canEdit",
        serialization_alias="canEdit",
        description="Whether you may act on the run: rerun, cancel, ask for fixes, boot or share its preview.",
    )
