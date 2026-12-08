from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class RunTimelineEvent(BaseModel):
    """RunTimelineEvent

    :param id: id
    :type id: str
    :param run_id: run_id
    :type run_id: str
    :param seq: The event's position on the run's timeline, from 1.
    :type seq: float
    :param type: What happened, such as `run_started`, `stage`, `patch_file`, `pull_request`, `preview_ready`, `qa_verdict` or `run_finished`. New types may appear; skip the ones you do not use.
    :type type: str
    :param payload: The event's details. Their shape depends on `type`.
    :type payload: Dict[str, Any]
    :param created_at: created_at
    :type created_at: str
    """

    id: str
    run_id: str = Field(validation_alias="runId", serialization_alias="runId")
    seq: float = Field(
        description="The event's position on the run's timeline, from 1."
    )
    type: str = Field(
        description="What happened, such as `run_started`, `stage`, `patch_file`, `pull_request`, `preview_ready`, `qa_verdict` or `run_finished`. New types may appear; skip the ones you do not use."
    )
    payload: Optional[Dict[str, Any]] = Field(
        description="The event's details. Their shape depends on `type`."
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
