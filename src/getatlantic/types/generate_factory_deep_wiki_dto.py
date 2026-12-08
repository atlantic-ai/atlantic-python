from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class GenerateFactoryDeepWikiDto(BaseModel):
    """GenerateFactoryDeepWikiDto

    :param organization_id: The organization the repository belongs to.
    :type organization_id: str
    :param repository: The repository, as `owner/repo`.
    :type repository: str
    """

    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="The organization the repository belongs to.",
    )
    repository: str = Field(description="The repository, as `owner/repo`.")
