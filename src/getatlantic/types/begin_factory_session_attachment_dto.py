from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BeginFactorySessionAttachmentDto(BaseModel):
    """BeginFactorySessionAttachmentDto

    :param organization_id: Organization the file is attached in
    :type organization_id: str
    :param name: The file’s own name, shown to members
    :type name: str
    :param bytes: The file’s exact size; the upload must send this many bytes
    :type bytes: float
    """

    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="Organization the file is attached in",
    )
    name: str = Field(description="The file’s own name, shown to members")
    bytes: float = Field(
        description="The file’s exact size; the upload must send this many bytes"
    )
