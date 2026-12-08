from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

WikiActorType = typing.Union[typing.Literal["member", "source", "system"], typing.Any]


class WikiActor(BaseModel):
    """WikiActor

    :param type: `member`: a person in the organization. `source`: the GitHub or Linear activity it came from. `system`: Atlantic.
    :type type: WikiActorType
    :param display_name: display_name
    :type display_name: str
    """

    type: WikiActorType = Field(
        description="`member`: a person in the organization. `source`: the GitHub or Linear activity it came from. `system`: Atlantic."
    )
    display_name: Optional[str] = Field(
        validation_alias="displayName", serialization_alias="displayName"
    )
