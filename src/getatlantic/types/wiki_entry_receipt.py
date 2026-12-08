from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .wiki_receipt_evidence import WikiReceiptEvidence

WikiEntryReceiptSource = typing.Union[
    typing.Literal["github", "linear", "factory_run", "member"], typing.Any
]


class WikiEntryReceipt(BaseModel):
    """WikiEntryReceipt

    :param id: id
    :type id: str
    :param source: source
    :type source: WikiEntryReceiptSource
    :param event_type: What happened at the source.
    :type event_type: str
    :param occurred_at: occurred_at
    :type occurred_at: str
    :param repository: repository
    :type repository: str
    :param url: Where to see it at the source.
    :type url: str
    :param summary: summary
    :type summary: str
    :param evidence: Whether it supports or contradicts the entry, and how much.
    :type evidence: List[WikiReceiptEvidence]
    """

    id: str
    source: WikiEntryReceiptSource
    event_type: str = Field(
        validation_alias="eventType",
        serialization_alias="eventType",
        description="What happened at the source.",
    )
    occurred_at: str = Field(
        validation_alias="occurredAt", serialization_alias="occurredAt"
    )
    repository: Optional[str]
    url: Optional[str] = Field(description="Where to see it at the source.")
    summary: Optional[str]
    evidence: List[WikiReceiptEvidence] = Field(
        description="Whether it supports or contradicts the entry, and how much."
    )
