from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RunDiffHunk(BaseModel):
    """RunDiffHunk

    :param old_start: old_start
    :type old_start: float
    :param old_lines: old_lines
    :type old_lines: float
    :param new_start: new_start
    :type new_start: float
    :param new_lines: new_lines
    :type new_lines: float
    :param lines: The lines, each starting with a space, `+` or `-`.
    :type lines: List[str]
    """

    old_start: float = Field(
        validation_alias="oldStart", serialization_alias="oldStart"
    )
    old_lines: float = Field(
        validation_alias="oldLines", serialization_alias="oldLines"
    )
    new_start: float = Field(
        validation_alias="newStart", serialization_alias="newStart"
    )
    new_lines: float = Field(
        validation_alias="newLines", serialization_alias="newLines"
    )
    lines: List[str] = Field(
        description="The lines, each starting with a space, `+` or `-`."
    )
