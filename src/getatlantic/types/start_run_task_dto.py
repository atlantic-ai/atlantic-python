from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class StartRunTaskDto(BaseModel):
    """StartRunTaskDto

    :param ref: Your own id for the task, kept on the run as `trigger.ref`. At most 140 characters.
    :type ref: str
    :param title: The task in one line, at most 200 characters.
    :type title: str
    :param detail: What the run is asked to do, at most 20,000 characters: the problem, where it shows, and what done looks like.
    :type detail: str
    :param automatic: True when nobody asked for this start by hand. The organization's automatic-runs setting then decides whether it starts, as it does for every unattended start., defaults to None
    :type automatic: bool, optional
    """

    ref: str = Field(
        description="Your own id for the task, kept on the run as `trigger.ref`. At most 140 characters."
    )
    title: str = Field(description="The task in one line, at most 200 characters.")
    detail: str = Field(
        description="What the run is asked to do, at most 20,000 characters: the problem, where it shows, and what done looks like."
    )
    automatic: Optional[bool] = Field(
        default=None,
        description="True when nobody asked for this start by hand. The organization's automatic-runs setting then decides whether it starts, as it does for every unattended start.",
    )
