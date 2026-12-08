from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .wiki_entry_version import WikiEntryVersion
from .wiki_entry_receipt import WikiEntryReceipt
from .wiki_entry_application import WikiEntryApplication
from .wiki_pagination import WikiPagination
from .wiki_actor import WikiActor

WikiEntryDetailKind = typing.Union[typing.Literal["context_fact", "lesson"], typing.Any]

WikiEntryDetailStatus = typing.Union[
    typing.Literal["active", "superseded", "deactivated"], typing.Any
]

WikiEntryDetailScope = typing.Union[
    typing.Literal["repository", "organization"], typing.Any
]

WikiEntryDetailSource = typing.Union[
    typing.Literal["github", "linear", "factory_run", "member"], typing.Any
]

WikiEntryDetailSourcesItem = typing.Union[
    typing.Literal["github", "linear", "factory_run", "member"], typing.Any
]


class WikiEntryDetail(BaseModel):
    """WikiEntryDetail

    :param id: id
    :type id: str
    :param kind: `context_fact`: a fact about how the repository or organization works. `lesson`: something learned from how earlier work went.
    :type kind: WikiEntryDetailKind
    :param status: Only `active` entries are used in new work. A `superseded` entry was replaced by a newer version (a correction or a promotion); a `deactivated` one was turned off.
    :type status: WikiEntryDetailStatus
    :param scope: `repository`: used for work in `repository` only. `organization`: used for work in every repository.
    :type scope: WikiEntryDetailScope
    :param repository: The repository, as `owner/repo`; null for organization scope.
    :type repository: str
    :param canonical_text: The entry itself, as the agent reads it.
    :type canonical_text: str
    :param rationale: Why the entry holds.
    :type rationale: str
    :param source: Where the entry first came from. `factory_run`: Atlantic’s own work. `member`: written by a person in the organization.
    :type source: WikiEntryDetailSource
    :param sources: Every kind of source that supports the entry.
    :type sources: List[WikiEntryDetailSourcesItem]
    :param confidence: confidence
    :type confidence: float
    :param receipt_count: How many pieces of evidence support the entry.
    :type receipt_count: float
    :param application_count: How many times work has used the entry.
    :type application_count: float
    :param last_applied_at: last_applied_at
    :type last_applied_at: str
    :param created_at: created_at
    :type created_at: str
    :param updated_at: updated_at
    :type updated_at: str
    :param tags: tags
    :type tags: List[str]
    :param paths: Repository paths the entry is about.
    :type paths: List[str]
    :param refs: Other things the entry refers to, such as issue keys.
    :type refs: List[str]
    :param version_chain: Every version of the entry, oldest first.
    :type version_chain: List[WikiEntryVersion]
    :param receipts: The evidence for the entry, one page of it (`receiptPage`, `receiptLimit`).
    :type receipts: List[WikiEntryReceipt]
    :param applications: The runs that used the entry, one page of them (`applicationPage`, `applicationLimit`).
    :type applications: List[WikiEntryApplication]
    :param receipt_pagination: receipt_pagination
    :type receipt_pagination: WikiPagination
    :param application_pagination: application_pagination
    :type application_pagination: WikiPagination
    :param attribution: attribution
    :type attribution: WikiActor
    """

    id: str
    kind: WikiEntryDetailKind = Field(
        description="`context_fact`: a fact about how the repository or organization works. `lesson`: something learned from how earlier work went."
    )
    status: WikiEntryDetailStatus = Field(
        description="Only `active` entries are used in new work. A `superseded` entry was replaced by a newer version (a correction or a promotion); a `deactivated` one was turned off."
    )
    scope: WikiEntryDetailScope = Field(
        description="`repository`: used for work in `repository` only. `organization`: used for work in every repository."
    )
    repository: Optional[str] = Field(
        description="The repository, as `owner/repo`; null for organization scope."
    )
    canonical_text: str = Field(
        validation_alias="canonicalText",
        serialization_alias="canonicalText",
        description="The entry itself, as the agent reads it.",
    )
    rationale: str = Field(description="Why the entry holds.")
    source: WikiEntryDetailSource = Field(
        description="Where the entry first came from. `factory_run`: Atlantic’s own work. `member`: written by a person in the organization."
    )
    sources: List[WikiEntryDetailSourcesItem] = Field(
        description="Every kind of source that supports the entry."
    )
    confidence: float
    receipt_count: float = Field(
        validation_alias="receiptCount",
        serialization_alias="receiptCount",
        description="How many pieces of evidence support the entry.",
    )
    application_count: float = Field(
        validation_alias="applicationCount",
        serialization_alias="applicationCount",
        description="How many times work has used the entry.",
    )
    last_applied_at: Optional[str] = Field(
        validation_alias="lastAppliedAt", serialization_alias="lastAppliedAt"
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    updated_at: str = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
    tags: List[str]
    paths: List[str] = Field(description="Repository paths the entry is about.")
    refs: List[str] = Field(
        description="Other things the entry refers to, such as issue keys."
    )
    version_chain: List[WikiEntryVersion] = Field(
        validation_alias="versionChain",
        serialization_alias="versionChain",
        description="Every version of the entry, oldest first.",
    )
    receipts: List[WikiEntryReceipt] = Field(
        description="The evidence for the entry, one page of it (`receiptPage`, `receiptLimit`)."
    )
    applications: List[WikiEntryApplication] = Field(
        description="The runs that used the entry, one page of them (`applicationPage`, `applicationLimit`)."
    )
    receipt_pagination: WikiPagination = Field(
        validation_alias="receiptPagination", serialization_alias="receiptPagination"
    )
    application_pagination: WikiPagination = Field(
        validation_alias="applicationPagination",
        serialization_alias="applicationPagination",
    )
    attribution: WikiActor
