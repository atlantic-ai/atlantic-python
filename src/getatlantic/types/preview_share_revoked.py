from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PreviewShareRevoked(BaseModel):
    """PreviewShareRevoked

    :param revoked: Always true.
    :type revoked: bool
    """

    revoked: bool = Field(description="Always true.")
