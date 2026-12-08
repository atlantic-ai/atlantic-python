from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class WikiEntryApplication(BaseModel):
    """WikiEntryApplication

    :param id: id
    :type id: str
    :param run_id: The run that used the entry.
    :type run_id: str
    :param stage: The step of the run that used it.
    :type stage: str
    :param applied_at: applied_at
    :type applied_at: str
    :param snapshot: The entry’s text as the run was given it.
    :type snapshot: str
    """

    id: str
    run_id: str = Field(
        validation_alias="runId",
        serialization_alias="runId",
        description="The run that used the entry.",
    )
    stage: str = Field(description="The step of the run that used it.")
    applied_at: str = Field(
        validation_alias="appliedAt", serialization_alias="appliedAt"
    )
    snapshot: Optional[str] = Field(
        description="The entry’s text as the run was given it."
    )
