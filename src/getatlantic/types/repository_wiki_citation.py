from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RepositoryWikiCitation(BaseModel):
    """RepositoryWikiCitation

    :param path: path
    :type path: str
    :param start_line: start_line
    :type start_line: float
    :param end_line: end_line
    :type end_line: float
    :param commit_sha: commit_sha
    :type commit_sha: str
    """

    path: str
    start_line: float = Field(
        validation_alias="startLine", serialization_alias="startLine"
    )
    end_line: float = Field(validation_alias="endLine", serialization_alias="endLine")
    commit_sha: str = Field(
        validation_alias="commitSha", serialization_alias="commitSha"
    )
