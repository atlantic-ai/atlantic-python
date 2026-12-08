from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

WikiEntryKind = typing.Union[typing.Literal["context_fact", "lesson"], typing.Any]

WikiEntryStatus = typing.Union[
    typing.Literal["active", "superseded", "deactivated"], typing.Any
]

WikiEntryScope = typing.Union[typing.Literal["repository", "organization"], typing.Any]

WikiEntrySource = typing.Union[
    typing.Literal["github", "linear", "factory_run", "member"], typing.Any
]

WikiEntrySourcesItem = typing.Union[
    typing.Literal["github", "linear", "factory_run", "member"], typing.Any
]


class WikiEntry(BaseModel):
    """WikiEntry

    :param id: id
    :type id: str
    :param kind: `context_fact`: a fact about how the repository or organization works. `lesson`: something learned from how earlier work went.
    :type kind: WikiEntryKind
    :param status: Only `active` entries are used in new work. A `superseded` entry was replaced by a newer version (a correction or a promotion); a `deactivated` one was turned off.
    :type status: WikiEntryStatus
    :param scope: `repository`: used for work in `repository` only. `organization`: used for work in every repository.
    :type scope: WikiEntryScope
    :param repository: The repository, as `owner/repo`; null for organization scope.
    :type repository: str
    :param canonical_text: The entry itself, as the agent reads it.
    :type canonical_text: str
    :param rationale: Why the entry holds.
    :type rationale: str
    :param source: Where the entry first came from. `factory_run`: Atlantic’s own work. `member`: written by a person in the organization.
    :type source: WikiEntrySource
    :param sources: Every kind of source that supports the entry.
    :type sources: List[WikiEntrySourcesItem]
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
    """

    id: str
    kind: WikiEntryKind = Field(
        description="`context_fact`: a fact about how the repository or organization works. `lesson`: something learned from how earlier work went."
    )
    status: WikiEntryStatus = Field(
        description="Only `active` entries are used in new work. A `superseded` entry was replaced by a newer version (a correction or a promotion); a `deactivated` one was turned off."
    )
    scope: WikiEntryScope = Field(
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
    source: WikiEntrySource = Field(
        description="Where the entry first came from. `factory_run`: Atlantic’s own work. `member`: written by a person in the organization."
    )
    sources: List[WikiEntrySourcesItem] = Field(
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
