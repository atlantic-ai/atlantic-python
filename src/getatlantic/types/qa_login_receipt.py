from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class QaLoginReceipt(BaseModel):
    """QaLoginReceipt

    :param accepted: Always true.
    :type accepted: bool
    :param repo: The repository the login was stored for.
    :type repo: str
    :param resumed: True when the run had stopped waiting for a login and now continues.
    :type resumed: bool
    """

    accepted: bool = Field(description="Always true.")
    repo: str = Field(description="The repository the login was stored for.")
    resumed: bool = Field(
        description="True when the run had stopped waiting for a login and now continues."
    )
