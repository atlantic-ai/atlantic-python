from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

DeleteFactoryWikiDtoConfirmation = typing.Union[typing.Literal["DELETE"], typing.Any]


class DeleteFactoryWikiDto(BaseModel):
    """DeleteFactoryWikiDto

    :param confirmation: Must be `DELETE`, to confirm the deletion.
    :type confirmation: DeleteFactoryWikiDtoConfirmation
    """

    confirmation: DeleteFactoryWikiDtoConfirmation = Field(
        default="DELETE", description="Must be `DELETE`, to confirm the deletion."
    )
