from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .start_run_task_dto import StartRunTaskDto

StartRunDtoCapability = typing.Union[
    typing.Literal["auto", "low", "medium", "high", "max"], typing.Any
]


class StartRunDto(BaseModel):
    """StartRunDto

    :param organization_id: The organization the run belongs to.
    :type organization_id: str
    :param stream_id: A UUID v4 you generate for this start. A start with a `task` is safe to retry with the same `streamId`: it returns the run the first request started.
    :type stream_id: str
    :param target_repos: Repositories (`owner/repo`) the run may change. It opens one pull request in each repository it actually changes. Defaults to the repositories selected in the organization's settings., defaults to None
    :type target_repos: List[str], optional
    :param target_repo: Deprecated: use `targetRepos`. Ignored when `targetRepos` is present., defaults to None
    :type target_repo: str, optional
    :param capability: How much effort the run spends on each step: `low`, `medium`, `high` or `max`, or `auto` to size it from the problem. Defaults to the organization's setting (`medium` when none is set)., defaults to None
    :type capability: StartRunDtoCapability, optional
    :param task: task, defaults to None
    :type task: StartRunTaskDto, optional
    """

    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="The organization the run belongs to.",
    )
    stream_id: str = Field(
        validation_alias="streamId",
        serialization_alias="streamId",
        description="A UUID v4 you generate for this start. A start with a `task` is safe to retry with the same `streamId`: it returns the run the first request started.",
    )
    target_repos: Optional[List[str]] = Field(
        validation_alias="targetRepos",
        serialization_alias="targetRepos",
        default=None,
        description="Repositories (`owner/repo`) the run may change. It opens one pull request in each repository it actually changes. Defaults to the repositories selected in the organization's settings.",
    )
    target_repo: Optional[str] = Field(
        validation_alias="targetRepo",
        serialization_alias="targetRepo",
        default=None,
        description="Deprecated: use `targetRepos`. Ignored when `targetRepos` is present.",
    )
    capability: Optional[StartRunDtoCapability] = Field(
        default=None,
        description="How much effort the run spends on each step: `low`, `medium`, `high` or `max`, or `auto` to size it from the problem. Defaults to the organization's setting (`medium` when none is set).",
    )
    task: Optional[StartRunTaskDto] = Field(default=None)
