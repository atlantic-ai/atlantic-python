from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .repository_profile import RepositoryProfile

RepositoryWikiListItemStatus = typing.Union[
    typing.Literal["idle", "queued", "generating", "ready", "failed"], typing.Any
]

RepositoryWikiListItemJobStatus = typing.Union[
    typing.Literal["queued", "running", "completed", "failed"], typing.Any
]


class RepositoryWikiListItem(BaseModel):
    """RepositoryWikiListItem

    :param id: The repository wiki id, for `GET /wiki/repositories/{id}`; null until a wiki was first generated.
    :type id: str
    :param repository: repository
    :type repository: str
    :param owner: owner
    :type owner: str
    :param name: name
    :type name: str
    :param hidden: Whether the organization hid it from the list.
    :type hidden: bool
    :param profile: profile
    :type profile: RepositoryProfile
    :param branch: branch
    :type branch: str
    :param status: `idle`: never generated. `queued` and `generating`: a generation is under way. `ready`: published. `failed`: the last generation failed (`lastError` says why); pages published before stay readable.
    :type status: RepositoryWikiListItemStatus
    :param progress: Progress of the running generation, from 0 to 100.
    :type progress: float
    :param job_status: job_status
    :type job_status: RepositoryWikiListItemJobStatus
    :param indexed_commit_sha: The commit the published wiki was written from.
    :type indexed_commit_sha: str
    :param generated_at: generated_at
    :type generated_at: str
    :param last_error: last_error
    :type last_error: str
    """

    id: Optional[str] = Field(
        description="The repository wiki id, for `GET /wiki/repositories/{id}`; null until a wiki was first generated."
    )
    repository: str
    owner: str
    name: str
    hidden: bool = Field(description="Whether the organization hid it from the list.")
    profile: Optional[RepositoryProfile]
    branch: Optional[str]
    status: RepositoryWikiListItemStatus = Field(
        description="`idle`: never generated. `queued` and `generating`: a generation is under way. `ready`: published. `failed`: the last generation failed (`lastError` says why); pages published before stay readable."
    )
    progress: float = Field(
        description="Progress of the running generation, from 0 to 100."
    )
    job_status: Optional[RepositoryWikiListItemJobStatus] = Field(
        validation_alias="jobStatus", serialization_alias="jobStatus"
    )
    indexed_commit_sha: Optional[str] = Field(
        validation_alias="indexedCommitSha",
        serialization_alias="indexedCommitSha",
        description="The commit the published wiki was written from.",
    )
    generated_at: Optional[str] = Field(
        validation_alias="generatedAt", serialization_alias="generatedAt"
    )
    last_error: Optional[str] = Field(
        validation_alias="lastError", serialization_alias="lastError"
    )
