from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RequestFixesDto(BaseModel):
    """RequestFixesDto

    :param guidance: What to change, in the requester’s own words. Empty means the findings already disclosed on the pull request., defaults to None
    :type guidance: str, optional
    """

    guidance: Optional[str] = Field(
        default=None,
        description="What to change, in the requester’s own words. Empty means the findings already disclosed on the pull request.",
    )
