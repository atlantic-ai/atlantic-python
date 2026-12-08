from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .repository_wiki_citation import RepositoryWikiCitation


class RepositoryWikiPage(BaseModel):
    """RepositoryWikiPage

    :param id: id
    :type id: str
    :param slug: slug
    :type slug: str
    :param title: title
    :type title: str
    :param parent_slug: The slug of the page this one sits under; null at the top.
    :type parent_slug: str
    :param sort_order: Position among its siblings, lowest first.
    :type sort_order: float
    :param summary: summary
    :type summary: str
    :param markdown: The page, in Markdown.
    :type markdown: str
    :param citations: The source lines the page is based on.
    :type citations: List[RepositoryWikiCitation]
    """

    id: str
    slug: str
    title: str
    parent_slug: Optional[str] = Field(
        validation_alias="parentSlug",
        serialization_alias="parentSlug",
        description="The slug of the page this one sits under; null at the top.",
    )
    sort_order: float = Field(
        validation_alias="sortOrder",
        serialization_alias="sortOrder",
        description="Position among its siblings, lowest first.",
    )
    summary: str
    markdown: str = Field(description="The page, in Markdown.")
    citations: List[RepositoryWikiCitation] = Field(
        description="The source lines the page is based on."
    )
