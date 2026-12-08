from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .github_account import GithubAccount


class GithubInstallation(BaseModel):
    """GithubInstallation

    :param installation_id: installation_id
    :type installation_id: str
    :param primary: True for the organization’s first installation.
    :type primary: bool
    :param repos: The repositories this installation grants, as `owner/repo`.
    :type repos: List[str]
    :param truncated: True when it grants more repositories than could be listed.
    :type truncated: bool
    :param account: account
    :type account: GithubAccount
    :param manage_url: The installation’s settings page on GitHub, where its repository access is changed.
    :type manage_url: str
    :param owners: For a GitHub organization: the logins of its owners, the people GitHub lets change the installation’s access. Null for a personal account or when GitHub could not say.
    :type owners: List[str]
    """

    installation_id: str = Field(
        validation_alias="installationId", serialization_alias="installationId"
    )
    primary: bool = Field(description="True for the organization’s first installation.")
    repos: List[str] = Field(
        description="The repositories this installation grants, as `owner/repo`."
    )
    truncated: bool = Field(
        description="True when it grants more repositories than could be listed."
    )
    account: GithubAccount
    manage_url: Optional[str] = Field(
        validation_alias="manageUrl",
        serialization_alias="manageUrl",
        description="The installation’s settings page on GitHub, where its repository access is changed.",
    )
    owners: Optional[List[str]] = Field(
        description="For a GitHub organization: the logins of its owners, the people GitHub lets change the installation’s access. Null for a personal account or when GitHub could not say."
    )
