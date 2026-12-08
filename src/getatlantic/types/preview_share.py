from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PreviewShare(BaseModel):
    """PreviewShare

    :param id: id
    :type id: str
    :param url: The link to send.
    :type url: str
    :param created_by_user_id: created_by_user_id
    :type created_by_user_id: str
    :param created_at: created_at
    :type created_at: str
    :param expires_at: When the link stops working.
    :type expires_at: str
    """

    id: str
    url: str = Field(description="The link to send.")
    created_by_user_id: str = Field(
        validation_alias="createdByUserId", serialization_alias="createdByUserId"
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    expires_at: str = Field(
        validation_alias="expiresAt",
        serialization_alias="expiresAt",
        description="When the link stops working.",
    )
