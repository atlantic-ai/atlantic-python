from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CorrectFactoryWikiDto(BaseModel):
    """CorrectFactoryWikiDto

    :param organization_id: The organization the entry belongs to.
    :type organization_id: str
    :param canonical_text: The entry's corrected text, as the agent should read it.
    :type canonical_text: str
    :param rationale: Why the correction is right. Kept with the new version.
    :type rationale: str
    """

    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="The organization the entry belongs to.",
    )
    canonical_text: str = Field(
        validation_alias="canonicalText",
        serialization_alias="canonicalText",
        description="The entry's corrected text, as the agent should read it.",
    )
    rationale: str = Field(
        description="Why the correction is right. Kept with the new version."
    )
