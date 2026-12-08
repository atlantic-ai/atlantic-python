from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class WikiPagination(BaseModel):
    """WikiPagination

    :param page: page
    :type page: float
    :param limit: limit
    :type limit: float
    :param total: total
    :type total: float
    :param total_pages: total_pages
    :type total_pages: float
    """

    page: float
    limit: float
    total: float
    total_pages: float = Field(
        validation_alias="totalPages", serialization_alias="totalPages"
    )
