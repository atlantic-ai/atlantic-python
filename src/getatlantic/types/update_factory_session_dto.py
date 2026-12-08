from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

UpdateFactorySessionDtoCapability = typing.Union[
    typing.Literal["auto", "low", "medium", "high", "max"], typing.Any
]

UpdateFactorySessionDtoAutonomy = typing.Union[
    typing.Literal["ask", "auto"], typing.Any
]


class UpdateFactorySessionDto(BaseModel):
    """UpdateFactorySessionDto

    :param target_repos: Repositories the session’s runs may change, each `owner/repo`. Absent or empty uses the organization’s own selection., defaults to None
    :type target_repos: List[str], optional
    :param capability: Capability tier for the runs the session starts, or `auto`. Absent follows the organization’s preset., defaults to None
    :type capability: UpdateFactorySessionDtoCapability, optional
    :param autonomy: `ask` (default): every change the agent proposes waits for a member’s approval. `auto`: changes are made at once., defaults to None
    :type autonomy: UpdateFactorySessionDtoAutonomy, optional
    """

    target_repos: Optional[List[str]] = Field(
        validation_alias="targetRepos",
        serialization_alias="targetRepos",
        default=None,
        description="Repositories the session’s runs may change, each `owner/repo`. Absent or empty uses the organization’s own selection.",
    )
    capability: Optional[UpdateFactorySessionDtoCapability] = Field(
        default=None,
        description="Capability tier for the runs the session starts, or `auto`. Absent follows the organization’s preset.",
    )
    autonomy: Optional[UpdateFactorySessionDtoAutonomy] = Field(
        default=None,
        description="`ask` (default): every change the agent proposes waits for a member’s approval. `auto`: changes are made at once.",
    )
