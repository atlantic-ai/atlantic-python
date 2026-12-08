from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class RunCounts(BaseModel):
    """RunCounts

    :param total: total
    :type total: float
    :param by_outcome: Runs under each outcome: a finished pull request's `merged` or `closed`, otherwise the run's status.
    :type by_outcome: Dict[str, int]
    """

    total: float
    by_outcome: Dict[str, int] = Field(
        validation_alias="byOutcome",
        serialization_alias="byOutcome",
        description="Runs under each outcome: a finished pull request's `merged` or `closed`, otherwise the run's status.",
    )
