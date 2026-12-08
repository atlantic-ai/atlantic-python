from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RunTrigger(BaseModel):
    """RunTrigger

    :param source: Where the work came from: `api` for a task given to `POST /runs`, or the connected source that reported it (`linear`, `github`, `hubspot`, `session`, …).
    :type source: str
    :param ref: The source's own reference for the record: for `api`, the task's `ref`.
    :type ref: str
    :param title: title
    :type title: str
    :param url: The record at its source., defaults to None
    :type url: str, optional
    :param detail: What the run was asked to do, as the record says it., defaults to None
    :type detail: str, optional
    """

    source: str = Field(
        description="Where the work came from: `api` for a task given to `POST /runs`, or the connected source that reported it (`linear`, `github`, `hubspot`, `session`, …)."
    )
    ref: str = Field(
        description="The source's own reference for the record: for `api`, the task's `ref`."
    )
    title: str
    url: Optional[str] = Field(default=None, description="The record at its source.")
    detail: Optional[str] = Field(
        default=None, description="What the run was asked to do, as the record says it."
    )
