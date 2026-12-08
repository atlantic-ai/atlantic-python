from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

RunRemedyOwner = typing.Union[typing.Literal["you", "factory"], typing.Any]


class RunRemedy(BaseModel):
    """RunRemedy

    :param kind: What went wrong, as a stable code.
    :type kind: str
    :param owner: `you`: something in your organization or repository has to change. `factory`: the problem is on our side.
    :type owner: RunRemedyOwner
    :param title: title
    :type title: str
    :param detail: What happened, in one sentence.
    :type detail: str
    :param repo: repo
    :type repo: str
    :param keys: Environment variable names the run found missing.
    :type keys: List[str]
    :param steps: What to do, in order.
    :type steps: List[str]
    :param resumable: True when supplying what is missing continues this run instead of starting a new one.
    :type resumable: bool
    """

    kind: str = Field(description="What went wrong, as a stable code.")
    owner: RunRemedyOwner = Field(
        description="`you`: something in your organization or repository has to change. `factory`: the problem is on our side."
    )
    title: str
    detail: str = Field(description="What happened, in one sentence.")
    repo: Optional[str]
    keys: List[str] = Field(
        description="Environment variable names the run found missing."
    )
    steps: List[str] = Field(description="What to do, in order.")
    resumable: bool = Field(
        description="True when supplying what is missing continues this run instead of starting a new one."
    )
