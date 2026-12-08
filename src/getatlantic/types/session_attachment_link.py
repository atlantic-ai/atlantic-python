from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SessionAttachmentLink(BaseModel):
    """SessionAttachmentLink

    :param url: Downloads the file. Valid for a few minutes.
    :type url: str
    """

    url: str = Field(description="Downloads the file. Valid for a few minutes.")
