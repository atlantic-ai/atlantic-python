from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FactoryRuleConditionsDto(BaseModel):
    """FactoryRuleConditionsDto

    :param sources: Where the run came from, such as `github`, `linear`, `session` or `automation`; `schedule` for an automatic start with no trigger, `manual` for a person's. Any of them., defaults to None
    :type sources: List[str], optional
    :param labels: Labels on the issue or ticket that started the run. Any of them., defaults to None
    :type labels: List[str], optional
    :param repositories: `owner/name` repositories the run works on, among those the organization works on. Any of them., defaults to None
    :type repositories: List[str], optional
    """

    sources: Optional[List[str]] = Field(
        default=None,
        description="Where the run came from, such as `github`, `linear`, `session` or `automation`; `schedule` for an automatic start with no trigger, `manual` for a person's. Any of them.",
    )
    labels: Optional[List[str]] = Field(
        default=None,
        description="Labels on the issue or ticket that started the run. Any of them.",
    )
    repositories: Optional[List[str]] = Field(
        default=None,
        description="`owner/name` repositories the run works on, among those the organization works on. Any of them.",
    )
