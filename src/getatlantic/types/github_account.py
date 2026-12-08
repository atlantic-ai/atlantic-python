from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class GithubAccount(BaseModel):
    """GithubAccount

    :param login: login
    :type login: str
    :param type: The GitHub account type, such as `Organization` or `User`.
    :type type: str
    """

    login: str
    type: str = Field(
        description="The GitHub account type, such as `Organization` or `User`."
    )
