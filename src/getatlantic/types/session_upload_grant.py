from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class SessionUploadGrant(BaseModel):
    """SessionUploadGrant

    :param url: Send the file’s bytes here with `PUT`. Valid for a few minutes.
    :type url: str
    :param headers: Headers the `PUT` must carry, exactly as given, with `Content-Length` equal to the size you declared.
    :type headers: Dict[str, str]
    """

    url: str = Field(
        description="Send the file’s bytes here with `PUT`. Valid for a few minutes."
    )
    headers: Dict[str, str] = Field(
        description="Headers the `PUT` must carry, exactly as given, with `Content-Length` equal to the size you declared."
    )
