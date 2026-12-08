from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SessionAttachment(BaseModel):
    """SessionAttachment

    :param id: id
    :type id: str
    :param name: The file’s name.
    :type name: str
    :param media_type: What the file’s bytes are, read from the bytes themselves once the upload is complete. `application/octet-stream` until then.
    :type media_type: str
    :param bytes: Size in bytes. `0` until the upload is complete.
    :type bytes: float
    """

    id: str
    name: str = Field(description="The file’s name.")
    media_type: str = Field(
        validation_alias="mediaType",
        serialization_alias="mediaType",
        description="What the file’s bytes are, read from the bytes themselves once the upload is complete. `application/octet-stream` until then.",
    )
    bytes: float = Field(description="Size in bytes. `0` until the upload is complete.")
