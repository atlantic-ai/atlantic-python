from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .skill_metadata import SkillMetadata
from .skill_version import SkillVersion
from .skill_installation import SkillInstallation

SkillVisibility = typing.Union[typing.Literal["private", "marketplace"], typing.Any]


class Skill(BaseModel):
    """Skill

    :param id: id
    :type id: str
    :param slug: slug
    :type slug: str
    :param name: For your own skill, from its latest version; for a marketplace skill, from its published version.
    :type name: str
    :param description: description
    :type description: str
    :param category: category
    :type category: str
    :param publisher: publisher
    :type publisher: str
    :param metadata: metadata
    :type metadata: SkillMetadata
    :param owner_organization_id: The organization that owns the skill; null for one Atlantic publishes.
    :type owner_organization_id: str
    :param visibility: `private`: only the owning organization sees it. `marketplace`: every organization can install it.
    :type visibility: SkillVisibility
    :param suspended: A suspended skill cannot be installed, enabled or used.
    :type suspended: bool
    :param latest_version: latest_version
    :type latest_version: SkillVersion
    :param published_version: published_version
    :type published_version: SkillVersion
    :param versions: Newest first. Every version of your own skill; only the published ones of another organization’s.
    :type versions: List[SkillVersion]
    :param installation: installation
    :type installation: SkillInstallation
    :param created_at: created_at
    :type created_at: str
    :param updated_at: updated_at
    :type updated_at: str
    """

    id: str
    slug: str
    name: str = Field(
        description="For your own skill, from its latest version; for a marketplace skill, from its published version."
    )
    description: str
    category: str
    publisher: str
    metadata: SkillMetadata
    owner_organization_id: Optional[str] = Field(
        validation_alias="ownerOrganizationId",
        serialization_alias="ownerOrganizationId",
        description="The organization that owns the skill; null for one Atlantic publishes.",
    )
    visibility: SkillVisibility = Field(
        description="`private`: only the owning organization sees it. `marketplace`: every organization can install it."
    )
    suspended: bool = Field(
        description="A suspended skill cannot be installed, enabled or used."
    )
    latest_version: Optional[SkillVersion] = Field(
        validation_alias="latestVersion", serialization_alias="latestVersion"
    )
    published_version: SkillVersion = Field(
        validation_alias="publishedVersion", serialization_alias="publishedVersion"
    )
    versions: List[SkillVersion] = Field(
        description="Newest first. Every version of your own skill; only the published ones of another organization’s."
    )
    installation: Optional[SkillInstallation]
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    updated_at: str = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
