from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .repository_wiki_list_item import RepositoryWikiListItem


class RepositoryWikiList(BaseModel):
    """RepositoryWikiList

    :param connected: Whether a GitHub installation is connected.
    :type connected: bool
    :param truncated: True when GitHub granted more repositories than could be listed.
    :type truncated: bool
    :param hidden: The repositories the organization hid, as `owner/repo`.
    :type hidden: List[str]
    :param repositories: Every repository the organization’s GitHub access grants.
    :type repositories: List[RepositoryWikiListItem]
    """

    connected: bool = Field(description="Whether a GitHub installation is connected.")
    truncated: bool = Field(
        description="True when GitHub granted more repositories than could be listed."
    )
    hidden: List[str] = Field(
        description="The repositories the organization hid, as `owner/repo`."
    )
    repositories: List[RepositoryWikiListItem] = Field(
        description="Every repository the organization’s GitHub access grants."
    )
