from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SubmitQaLoginDto(BaseModel):
    """SubmitQaLoginDto

    :param email: The account the QA agent signs in as (email or username).
    :type email: str
    :param password: The password for that account.
    :type password: str
    """

    email: str = Field(
        description="The account the QA agent signs in as (email or username)."
    )
    password: str = Field(description="The password for that account.")
