from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .factory_work_grant_dto import FactoryWorkGrantDto


class ReplaceFactoryWorkGrantsDto(BaseModel):
    """ReplaceFactoryWorkGrantsDto

    :param grants: Every member and group it is shared with; anyone left out loses access. An empty list removes every share.
    :type grants: List[FactoryWorkGrantDto]
    """

    grants: List[FactoryWorkGrantDto] = Field(
        description="Every member and group it is shared with; anyone left out loses access. An empty list removes every share."
    )
