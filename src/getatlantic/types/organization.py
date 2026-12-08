from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class Organization(BaseModel):
    """Organization

    :param id: Send it as `organizationId` on the other routes.
    :type id: str
    :param name: name
    :type name: str
    :param slug: slug
    :type slug: str
    :param owner_id: The owner’s user id.
    :type owner_id: str
    :param logo_url: The API path the organization’s logo is served from; null when it has none.
    :type logo_url: str
    :param created_at: created_at
    :type created_at: str
    :param updated_at: updated_at
    :type updated_at: str
    """

    id: str = Field(description="Send it as `organizationId` on the other routes.")
    name: str
    slug: str
    owner_id: str = Field(
        validation_alias="ownerId",
        serialization_alias="ownerId",
        description="The owner’s user id.",
    )
    logo_url: Optional[str] = Field(
        validation_alias="logoUrl",
        serialization_alias="logoUrl",
        description="The API path the organization’s logo is served from; null when it has none.",
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    updated_at: str = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
