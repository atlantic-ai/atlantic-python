from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RuleConditions(BaseModel):
    """RuleConditions

    :param sources: Where the run came from, as its trigger records it, such as `github`, `linear`, `session` or `automation`; `schedule` for an automatic start with no trigger, `manual` for a person's. Lower case.
    :type sources: List[str]
    :param labels: Labels on the issue or ticket that started the run, compared without regard to case.
    :type labels: List[str]
    :param repositories: `owner/name` repositories the run works on. Lower case.
    :type repositories: List[str]
    """

    sources: List[str] = Field(
        description="Where the run came from, as its trigger records it, such as `github`, `linear`, `session` or `automation`; `schedule` for an automatic start with no trigger, `manual` for a person's. Lower case."
    )
    labels: List[str] = Field(
        description="Labels on the issue or ticket that started the run, compared without regard to case."
    )
    repositories: List[str] = Field(
        description="`owner/name` repositories the run works on. Lower case."
    )
