from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class UploadImageForMessageRequest(BaseModel):
    """UploadImageForMessageRequest

    :param file: file
    :type file: bytes
    """

    file: bytes
