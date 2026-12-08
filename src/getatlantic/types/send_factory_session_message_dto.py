from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SendFactorySessionMessageDto(BaseModel):
    """SendFactorySessionMessageDto

    :param body: The message.
    :type body: str
    :param attachment_ids: Files uploaded with `POST /sessions/attachments/uploads` that ride on this message., defaults to None
    :type attachment_ids: List[str], optional
    """

    body: str = Field(description="The message.")
    attachment_ids: Optional[List[str]] = Field(
        validation_alias="attachmentIds",
        serialization_alias="attachmentIds",
        default=None,
        description="Files uploaded with `POST /sessions/attachments/uploads` that ride on this message.",
    )
