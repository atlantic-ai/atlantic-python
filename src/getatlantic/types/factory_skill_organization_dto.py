from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FactorySkillOrganizationDto(BaseModel):
    """FactorySkillOrganizationDto

    :param organization_id: The organization the skill belongs to or is installed in.
    :type organization_id: str
    """

    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="The organization the skill belongs to or is installed in.",
    )
