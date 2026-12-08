from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SkillSourceKind = typing.Union[
    typing.Literal["official", "community", "reference"], typing.Any
]


class SkillSource(BaseModel):
    """SkillSource

    :param name: name
    :type name: str
    :param url: A public HTTPS address of the source.
    :type url: str
    :param license: license, defaults to None
    :type license: str, optional
    :param kind: kind, defaults to None
    :type kind: SkillSourceKind, optional
    :param revision: The revision of the source the skill was written from., defaults to None
    :type revision: str, optional
    """

    name: str
    url: str = Field(description="A public HTTPS address of the source.")
    license: Optional[str] = Field(default=None)
    kind: Optional[SkillSourceKind] = Field(default=None)
    revision: Optional[str] = Field(
        default=None,
        description="The revision of the source the skill was written from.",
    )
