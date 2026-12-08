from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .github_account import GithubAccount
from .github_installation import GithubInstallation


class RepositoryAccess(BaseModel):
    """RepositoryAccess

    :param connected: Whether a GitHub installation is connected.
    :type connected: bool
    :param repos: Every repository the organization’s installations grant, as `owner/repo`.
    :type repos: List[str]
    :param truncated: True when GitHub granted more repositories than could be listed.
    :type truncated: bool
    :param stale: True when GitHub could not be reached and `repos` is the organization’s last saved selection., defaults to None
    :type stale: bool, optional
    :param account: account, defaults to None
    :type account: GithubAccount, optional
    :param manage_url: The first installation’s settings page on GitHub., defaults to None
    :type manage_url: str, optional
    :param installations: Every installation connected to the organization, first one first., defaults to None
    :type installations: List[GithubInstallation], optional
    """

    connected: bool = Field(description="Whether a GitHub installation is connected.")
    repos: List[str] = Field(
        description="Every repository the organization’s installations grant, as `owner/repo`."
    )
    truncated: bool = Field(
        description="True when GitHub granted more repositories than could be listed."
    )
    stale: Optional[bool] = Field(
        default=None,
        description="True when GitHub could not be reached and `repos` is the organization’s last saved selection.",
    )
    account: Optional[GithubAccount] = Field(default=None)
    manage_url: Optional[str] = Field(
        validation_alias="manageUrl",
        serialization_alias="manageUrl",
        default=None,
        description="The first installation’s settings page on GitHub.",
    )
    installations: Optional[List[GithubInstallation]] = Field(
        default=None,
        description="Every installation connected to the organization, first one first.",
    )
