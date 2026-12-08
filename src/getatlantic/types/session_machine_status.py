from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SessionMachineStatusState = typing.Union[
    typing.Literal["asleep", "waking", "starting", "ready"], typing.Any
]


class SessionMachineStatus(BaseModel):
    """SessionMachineStatus

    :param repositories: Repositories, each `owner/repo`, whose environment the machine has.
    :type repositories: List[str]
    :param state: `asleep`: none is running; the next command brings one up. `waking` or `starting`: one is coming up. `ready`: commands run at once.
    :type state: SessionMachineStatusState
    """

    repositories: List[str] = Field(
        description="Repositories, each `owner/repo`, whose environment the machine has."
    )
    state: SessionMachineStatusState = Field(
        description="`asleep`: none is running; the next command brings one up. `waking` or `starting`: one is coming up. `ready`: commands run at once."
    )
