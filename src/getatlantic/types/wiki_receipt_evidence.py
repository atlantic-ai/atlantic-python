from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

WikiReceiptEvidenceRelation = typing.Union[
    typing.Literal["support", "contradiction"], typing.Any
]


class WikiReceiptEvidence(BaseModel):
    """WikiReceiptEvidence

    :param relation: relation
    :type relation: WikiReceiptEvidenceRelation
    :param evidence_weight: How much this evidence counts.
    :type evidence_weight: float
    """

    relation: WikiReceiptEvidenceRelation
    evidence_weight: float = Field(
        validation_alias="evidenceWeight",
        serialization_alias="evidenceWeight",
        description="How much this evidence counts.",
    )
