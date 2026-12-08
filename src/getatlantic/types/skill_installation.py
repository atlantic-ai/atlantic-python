from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SkillInstallation(BaseModel):
    """SkillInstallation

    :param id: id
    :type id: str
    :param enabled: Whether the agent may use the skill in this organization’s work.
    :type enabled: bool
    :param installed_at: installed_at
    :type installed_at: str
    """

    id: str
    enabled: bool = Field(
        description="Whether the agent may use the skill in this organization’s work."
    )
    installed_at: str = Field(
        validation_alias="installedAt", serialization_alias="installedAt"
    )
