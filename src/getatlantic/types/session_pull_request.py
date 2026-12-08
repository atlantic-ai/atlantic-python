from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class SessionPullRequest(BaseModel):
    """SessionPullRequest

    :param repository: repository
    :type repository: str
    :param number: number
    :type number: float
    :param url: url
    :type url: str
    :param branch: branch
    :type branch: str
    """

    repository: str
    number: float
    url: Optional[str]
    branch: Optional[str]
