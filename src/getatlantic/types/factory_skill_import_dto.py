from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .skill_metadata import SkillMetadata


class FactorySkillImportDto(BaseModel):
    """FactorySkillImportDto

    :param metadata: metadata, defaults to None
    :type metadata: SkillMetadata, optional
    :param markdown: The SKILL.md file's text. Required unless `content` is sent instead., defaults to None
    :type markdown: str, optional
    :param content: The same text as `markdown`, under the name `POST /skills` uses., defaults to None
    :type content: str, optional
    :param name: The skill's name. Required here or in the frontmatter., defaults to None
    :type name: str, optional
    :param description: What the skill is for., defaults to None
    :type description: str, optional
    :param category: A category to group it under; `Custom` when none is given., defaults to None
    :type category: str, optional
    :param organization_id: The organization the skill belongs to or is installed in.
    :type organization_id: str
    """

    metadata: Optional[SkillMetadata] = Field(default=None)
    markdown: Optional[str] = Field(
        default=None,
        description="The SKILL.md file's text. Required unless `content` is sent instead.",
    )
    content: Optional[str] = Field(
        default=None,
        description="The same text as `markdown`, under the name `POST /skills` uses.",
    )
    name: Optional[str] = Field(
        default=None,
        description="The skill's name. Required here or in the frontmatter.",
    )
    description: Optional[str] = Field(
        default=None, description="What the skill is for."
    )
    category: Optional[str] = Field(
        default=None,
        description="A category to group it under; `Custom` when none is given.",
    )
    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="The organization the skill belongs to or is installed in.",
    )
