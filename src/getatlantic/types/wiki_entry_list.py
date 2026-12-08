from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .wiki_entry import WikiEntry


class WikiEntryList(BaseModel):
    """WikiEntryList

    :param entries: entries
    :type entries: List[WikiEntry]
    :param page: page
    :type page: float
    :param limit: limit
    :type limit: float
    :param total: Entries matching the filters, on all pages.
    :type total: float
    :param total_pages: total_pages
    :type total_pages: float
    """

    entries: List[WikiEntry]
    page: float
    limit: float
    total: float = Field(description="Entries matching the filters, on all pages.")
    total_pages: float = Field(
        validation_alias="totalPages", serialization_alias="totalPages"
    )
