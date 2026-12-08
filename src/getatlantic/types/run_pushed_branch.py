from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class RunPushedBranch(BaseModel):
    """RunPushedBranch

    :param repo: repo
    :type repo: str
    :param branch: branch
    :type branch: str
    :param head_sha: head_sha
    :type head_sha: str
    :param url: The comparison with the base branch.
    :type url: str
    :param removed: True once the branch was deleted; `url` then no longer resolves.
    :type removed: bool
    """

    repo: str
    branch: str
    head_sha: Optional[str] = Field(
        validation_alias="headSha", serialization_alias="headSha"
    )
    url: str = Field(description="The comparison with the base branch.")
    removed: bool = Field(
        description="True once the branch was deleted; `url` then no longer resolves."
    )
