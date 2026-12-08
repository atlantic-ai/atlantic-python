from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

RunPullRequestOutcome = typing.Union[typing.Literal["merged", "closed"], typing.Any]


class RunPullRequest(BaseModel):
    """RunPullRequest

    :param number: number
    :type number: float
    :param url: url
    :type url: str
    :param opened_at: When the pull request was opened., defaults to None
    :type opened_at: str, optional
    :param outcome: How it ended. Null while it is open., defaults to None
    :type outcome: RunPullRequestOutcome, optional
    :param closed_at: closed_at, defaults to None
    :type closed_at: str, optional
    """

    number: float
    url: str
    opened_at: Optional[str] = Field(
        validation_alias="openedAt",
        serialization_alias="openedAt",
        default=None,
        description="When the pull request was opened.",
    )
    outcome: Optional[RunPullRequestOutcome] = Field(
        default=None, description="How it ended. Null while it is open."
    )
    closed_at: Optional[str] = Field(
        validation_alias="closedAt", serialization_alias="closedAt", default=None
    )
