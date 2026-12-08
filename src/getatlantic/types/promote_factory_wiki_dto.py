from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PromoteFactoryWikiDto(BaseModel):
    """PromoteFactoryWikiDto

    :param organization_id: The organization the entry belongs to.
    :type organization_id: str
    :param rationale: Why the entry holds for every repository.
    :type rationale: str
    """

    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="The organization the entry belongs to.",
    )
    rationale: str = Field(description="Why the entry holds for every repository.")
