from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PreviewAccess(BaseModel):
    """PreviewAccess

    :param url: Open this address in a browser within a minute: it signs the browser in to the preview and lands on the path asked for.
    :type url: str
    """

    url: str = Field(
        description="Open this address in a browser within a minute: it signs the browser in to the preview and lands on the path asked for."
    )
