from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .skill_metadata import SkillMetadata

SkillVersionStatus = typing.Union[
    typing.Literal[
        "draft",
        "application_submitted",
        "under_review",
        "published",
        "changes_requested",
        "rejected",
        "suspended",
    ],
    typing.Any,
]


class SkillVersion(BaseModel):
    """SkillVersion

    :param id: id
    :type id: str
    :param skill_id: skill_id
    :type skill_id: str
    :param version: Numbered from 1; each new version gets the next number.
    :type version: float
    :param name: name
    :type name: str
    :param description: description
    :type description: str
    :param category: category
    :type category: str
    :param instructions: The instructions the agent follows: the skill’s content without its frontmatter.
    :type instructions: str
    :param metadata: metadata
    :type metadata: SkillMetadata
    :param content_hash: SHA-256 of `instructions`. A version never changes.
    :type content_hash: str
    :param status: A new version is a `draft`. Versions submitted to the marketplace move through review; only a `published` version is visible to other organizations.
    :type status: SkillVersionStatus
    :param review_note: What a marketplace reviewer said, if anything.
    :type review_note: str
    :param submitted_at: submitted_at
    :type submitted_at: str
    :param reviewed_at: reviewed_at
    :type reviewed_at: str
    :param created_at: created_at
    :type created_at: str
    :param created_by_user_id: created_by_user_id
    :type created_by_user_id: str
    """

    id: str
    skill_id: str = Field(validation_alias="skillId", serialization_alias="skillId")
    version: float = Field(
        description="Numbered from 1; each new version gets the next number."
    )
    name: str
    description: str
    category: str
    instructions: str = Field(
        description="The instructions the agent follows: the skill’s content without its frontmatter."
    )
    metadata: SkillMetadata
    content_hash: str = Field(
        validation_alias="contentHash",
        serialization_alias="contentHash",
        description="SHA-256 of `instructions`. A version never changes.",
    )
    status: SkillVersionStatus = Field(
        description="A new version is a `draft`. Versions submitted to the marketplace move through review; only a `published` version is visible to other organizations."
    )
    review_note: Optional[str] = Field(
        validation_alias="reviewNote",
        serialization_alias="reviewNote",
        description="What a marketplace reviewer said, if anything.",
    )
    submitted_at: Optional[str] = Field(
        validation_alias="submittedAt", serialization_alias="submittedAt"
    )
    reviewed_at: Optional[str] = Field(
        validation_alias="reviewedAt", serialization_alias="reviewedAt"
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    created_by_user_id: Optional[str] = Field(
        validation_alias="createdByUserId", serialization_alias="createdByUserId"
    )
