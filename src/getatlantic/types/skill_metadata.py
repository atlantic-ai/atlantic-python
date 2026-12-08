from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .skill_source import SkillSource

SkillMetadataRequirementsItem = typing.Union[
    typing.Literal["repository", "shell", "integration", "source_material"], typing.Any
]


class SkillMetadata(BaseModel):
    """SkillMetadata

    :param tags: tags
    :type tags: List[str]
    :param requirements: What the skill needs to be useful.
    :type requirements: List[SkillMetadataRequirementsItem]
    :param sources: Where the skill’s guidance comes from.
    :type sources: List[SkillSource]
    :param curated: Set by Atlantic on skills it curates., defaults to None
    :type curated: bool, optional
    :param rank: Set by Atlantic: where a curated skill is recommended, lowest first., defaults to None
    :type rank: float, optional
    """

    tags: List[str]
    requirements: List[SkillMetadataRequirementsItem] = Field(
        description="What the skill needs to be useful."
    )
    sources: List[SkillSource] = Field(
        description="Where the skill’s guidance comes from."
    )
    curated: Optional[bool] = Field(
        default=None, description="Set by Atlantic on skills it curates."
    )
    rank: Optional[float] = Field(
        default=None,
        description="Set by Atlantic: where a curated skill is recommended, lowest first.",
    )
