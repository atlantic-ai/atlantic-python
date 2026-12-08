from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

RepositoryWikiStateStatus = typing.Union[
    typing.Literal["idle", "queued", "generating", "ready", "failed"], typing.Any
]


class RepositoryWikiState(BaseModel):
    """RepositoryWikiState

    :param id: id
    :type id: str
    :param repository: repository
    :type repository: str
    :param branch: branch
    :type branch: str
    :param status: `idle`: never generated. `queued` and `generating`: a generation is under way. `ready`: published. `failed`: the last generation failed (`lastError` says why); pages published before stay readable.
    :type status: RepositoryWikiStateStatus
    :param indexed_commit_sha: indexed_commit_sha
    :type indexed_commit_sha: str
    :param generated_at: generated_at
    :type generated_at: str
    :param last_error: last_error
    :type last_error: str
    """

    id: str
    repository: str
    branch: str
    status: RepositoryWikiStateStatus = Field(
        description="`idle`: never generated. `queued` and `generating`: a generation is under way. `ready`: published. `failed`: the last generation failed (`lastError` says why); pages published before stay readable."
    )
    indexed_commit_sha: Optional[str] = Field(
        validation_alias="indexedCommitSha", serialization_alias="indexedCommitSha"
    )
    generated_at: Optional[str] = Field(
        validation_alias="generatedAt", serialization_alias="generatedAt"
    )
    last_error: Optional[str] = Field(
        validation_alias="lastError", serialization_alias="lastError"
    )
