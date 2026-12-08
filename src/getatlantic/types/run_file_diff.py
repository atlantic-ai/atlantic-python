from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .run_diff_hunk import RunDiffHunk


class RunFileDiff(BaseModel):
    """RunFileDiff

    :param path: The repository and the file, as `owner/repo:path`.
    :type path: str
    :param hunks: hunks
    :type hunks: List[RunDiffHunk]
    :param hunks_truncated: True when the diff was cut short (very large files) or is not available (binary files)., defaults to None
    :type hunks_truncated: bool, optional
    """

    path: str = Field(description="The repository and the file, as `owner/repo:path`.")
    hunks: List[RunDiffHunk]
    hunks_truncated: Optional[bool] = Field(
        validation_alias="hunksTruncated",
        serialization_alias="hunksTruncated",
        default=None,
        description="True when the diff was cut short (very large files) or is not available (binary files).",
    )
