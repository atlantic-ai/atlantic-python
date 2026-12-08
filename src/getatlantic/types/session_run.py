from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SessionRunStatus = typing.Union[
    typing.Literal[
        "queued",
        "running",
        "succeeded",
        "partial",
        "failed",
        "cancelled",
        "duplicate",
        "nothing_to_do",
    ],
    typing.Any,
]

SessionRunPrOutcome = typing.Union[typing.Literal["merged", "closed"], typing.Any]

SessionRunQaVerdict = typing.Union[
    typing.Literal["pass", "fail", "inconclusive", "error", "skipped"], typing.Any
]


class SessionRun(BaseModel):
    """SessionRun

    :param id: id
    :type id: str
    :param status: status
    :type status: SessionRunStatus
    :param stage: The step the run is at.
    :type stage: str
    :param title: title
    :type title: str
    :param pull_request_url: pull_request_url
    :type pull_request_url: str
    :param pull_request_number: pull_request_number
    :type pull_request_number: float
    :param pr_outcome: What became of the pull request: `closed` means closed without merging. Null while it is open, or when there is none.
    :type pr_outcome: SessionRunPrOutcome
    :param preview_url: Where the run’s change can be tried.
    :type preview_url: str
    :param qa_verdict: What testing the change in a browser found; null when it has not run.
    :type qa_verdict: SessionRunQaVerdict
    :param created_at: created_at
    :type created_at: str
    :param finished_at: finished_at
    :type finished_at: str
    """

    id: str
    status: SessionRunStatus
    stage: Optional[str] = Field(description="The step the run is at.")
    title: Optional[str]
    pull_request_url: Optional[str] = Field(
        validation_alias="pullRequestUrl", serialization_alias="pullRequestUrl"
    )
    pull_request_number: Optional[float] = Field(
        validation_alias="pullRequestNumber", serialization_alias="pullRequestNumber"
    )
    pr_outcome: Optional[SessionRunPrOutcome] = Field(
        validation_alias="prOutcome",
        serialization_alias="prOutcome",
        description="What became of the pull request: `closed` means closed without merging. Null while it is open, or when there is none.",
    )
    preview_url: Optional[str] = Field(
        validation_alias="previewUrl",
        serialization_alias="previewUrl",
        description="Where the run’s change can be tried.",
    )
    qa_verdict: Optional[SessionRunQaVerdict] = Field(
        validation_alias="qaVerdict",
        serialization_alias="qaVerdict",
        description="What testing the change in a browser found; null when it has not run.",
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    finished_at: Optional[str] = Field(
        validation_alias="finishedAt", serialization_alias="finishedAt"
    )
