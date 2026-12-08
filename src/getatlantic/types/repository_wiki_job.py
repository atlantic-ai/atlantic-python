from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

RepositoryWikiJobStatus = typing.Union[
    typing.Literal["queued", "running", "completed", "failed"], typing.Any
]


class RepositoryWikiJob(BaseModel):
    """RepositoryWikiJob

    :param id: id
    :type id: str
    :param status: status
    :type status: RepositoryWikiJobStatus
    :param progress: From 0 to 100.
    :type progress: float
    :param error: error
    :type error: str
    :param started_at: started_at
    :type started_at: str
    :param finished_at: finished_at
    :type finished_at: str
    """

    id: str
    status: RepositoryWikiJobStatus
    progress: float = Field(description="From 0 to 100.")
    error: Optional[str]
    started_at: Optional[str] = Field(
        validation_alias="startedAt", serialization_alias="startedAt"
    )
    finished_at: Optional[str] = Field(
        validation_alias="finishedAt", serialization_alias="finishedAt"
    )
