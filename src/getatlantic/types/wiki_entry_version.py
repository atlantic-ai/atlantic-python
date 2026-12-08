from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .wiki_actor import WikiActor

WikiEntryVersionStatus = typing.Union[
    typing.Literal["active", "superseded", "deactivated"], typing.Any
]

WikiEntryVersionRelation = typing.Union[
    typing.Literal["origin", "correction", "promotion", "superseded_by"], typing.Any
]


class WikiEntryVersion(BaseModel):
    """WikiEntryVersion

    :param id: id
    :type id: str
    :param status: status
    :type status: WikiEntryVersionStatus
    :param relation: How this version relates to the one before it.
    :type relation: WikiEntryVersionRelation
    :param actor: actor
    :type actor: WikiActor
    :param created_at: created_at
    :type created_at: str
    """

    id: str
    status: WikiEntryVersionStatus
    relation: WikiEntryVersionRelation = Field(
        description="How this version relates to the one before it."
    )
    actor: WikiActor
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
