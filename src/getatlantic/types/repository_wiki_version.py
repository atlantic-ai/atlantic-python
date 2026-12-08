from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class RepositoryWikiVersion(BaseModel):
    """RepositoryWikiVersion

    :param id: id
    :type id: str
    :param commit_sha: The commit the pages were written from.
    :type commit_sha: str
    :param branch: branch
    :type branch: str
    :param published_at: published_at
    :type published_at: str
    """

    id: str
    commit_sha: str = Field(
        validation_alias="commitSha",
        serialization_alias="commitSha",
        description="The commit the pages were written from.",
    )
    branch: str
    published_at: Optional[str] = Field(
        validation_alias="publishedAt", serialization_alias="publishedAt"
    )
