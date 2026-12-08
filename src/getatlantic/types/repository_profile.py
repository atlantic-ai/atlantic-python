from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class RepositoryProfile(BaseModel):
    """RepositoryProfile

    :param description: description
    :type description: str
    :param language: language
    :type language: str
    :param private: private
    :type private: bool
    :param fork: fork
    :type fork: bool
    :param archived: archived
    :type archived: bool
    :param default_branch: default_branch
    :type default_branch: str
    :param html_url: html_url
    :type html_url: str
    :param homepage: homepage
    :type homepage: str
    :param stars: stars
    :type stars: float
    :param forks: forks
    :type forks: float
    :param open_issues: open_issues
    :type open_issues: float
    :param topics: topics
    :type topics: List[str]
    :param license: license
    :type license: str
    :param size_kb: size_kb
    :type size_kb: float
    :param pushed_at: pushed_at
    :type pushed_at: str
    :param updated_at: updated_at
    :type updated_at: str
    """

    description: Optional[str]
    language: Optional[str]
    private: bool
    fork: bool
    archived: bool
    default_branch: Optional[str] = Field(
        validation_alias="defaultBranch", serialization_alias="defaultBranch"
    )
    html_url: Optional[str] = Field(
        validation_alias="htmlUrl", serialization_alias="htmlUrl"
    )
    homepage: Optional[str]
    stars: Optional[float]
    forks: Optional[float]
    open_issues: Optional[float] = Field(
        validation_alias="openIssues", serialization_alias="openIssues"
    )
    topics: List[str]
    license: Optional[str]
    size_kb: Optional[float] = Field(
        validation_alias="sizeKb", serialization_alias="sizeKb"
    )
    pushed_at: Optional[str] = Field(
        validation_alias="pushedAt", serialization_alias="pushedAt"
    )
    updated_at: Optional[str] = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
