from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

StartFactorySessionDtoCapability = typing.Union[
    typing.Literal["auto", "low", "medium", "high", "max"], typing.Any
]

StartFactorySessionDtoAutonomy = typing.Union[typing.Literal["ask", "auto"], typing.Any]


class StartFactorySessionDto(BaseModel):
    """StartFactorySessionDto

    :param target_repos: Repositories the session’s runs may change, each `owner/repo`. Absent or empty uses the organization’s own selection., defaults to None
    :type target_repos: List[str], optional
    :param capability: Capability tier for the runs the session starts, or `auto`. Absent follows the organization’s preset., defaults to None
    :type capability: StartFactorySessionDtoCapability, optional
    :param autonomy: `ask` (default): every change the agent proposes waits for a member’s approval. `auto`: changes are made at once., defaults to None
    :type autonomy: StartFactorySessionDtoAutonomy, optional
    :param organization_id: Organization the session belongs to
    :type organization_id: str
    :param prompt: The first message. Its first line becomes the session title.
    :type prompt: str
    :param attachment_ids: Files uploaded with `POST /sessions/attachments/uploads` that ride on this message., defaults to None
    :type attachment_ids: List[str], optional
    """

    target_repos: Optional[List[str]] = Field(
        validation_alias="targetRepos",
        serialization_alias="targetRepos",
        default=None,
        description="Repositories the session’s runs may change, each `owner/repo`. Absent or empty uses the organization’s own selection.",
    )
    capability: Optional[StartFactorySessionDtoCapability] = Field(
        default=None,
        description="Capability tier for the runs the session starts, or `auto`. Absent follows the organization’s preset.",
    )
    autonomy: Optional[StartFactorySessionDtoAutonomy] = Field(
        default=None,
        description="`ask` (default): every change the agent proposes waits for a member’s approval. `auto`: changes are made at once.",
    )
    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="Organization the session belongs to",
    )
    prompt: str = Field(
        description="The first message. Its first line becomes the session title."
    )
    attachment_ids: Optional[List[str]] = Field(
        validation_alias="attachmentIds",
        serialization_alias="attachmentIds",
        default=None,
        description="Files uploaded with `POST /sessions/attachments/uploads` that ride on this message.",
    )
