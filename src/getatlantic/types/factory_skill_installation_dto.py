from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FactorySkillInstallationDto(BaseModel):
    """FactorySkillInstallationDto

    :param organization_id: The organization the skill belongs to or is installed in.
    :type organization_id: str
    :param enabled: `true` to enable the skill, `false` to pause it.
    :type enabled: bool
    """

    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="The organization the skill belongs to or is installed in.",
    )
    enabled: bool = Field(
        description="`true` to enable the skill, `false` to pause it."
    )
