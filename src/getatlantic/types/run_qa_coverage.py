from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .run_qa_scenario import RunQaScenario

Verdict = typing.Union[typing.Literal["pass", "fail", "error", "not_ready"], typing.Any]


class RunQaCoverage(BaseModel):
    """RunQaCoverage

    :param run_id: run_id
    :type run_id: str
    :param authored_shas: The commits the scenarios were tested on.
    :type authored_shas: List[str]
    :param verdict: `pass` once every required scenario passed; `not_ready` while any is still to run.
    :type verdict: Verdict
    :param summary: summary
    :type summary: str
    :param required: Required scenarios.
    :type required: float
    :param passed: Required scenarios that passed.
    :type passed: float
    :param finished_at: finished_at
    :type finished_at: str
    :param scenarios: scenarios
    :type scenarios: List[RunQaScenario]
    """

    run_id: str = Field(validation_alias="runId", serialization_alias="runId")
    authored_shas: List[str] = Field(
        validation_alias="authoredShas",
        serialization_alias="authoredShas",
        description="The commits the scenarios were tested on.",
    )
    verdict: Verdict = Field(
        description="`pass` once every required scenario passed; `not_ready` while any is still to run."
    )
    summary: str
    required: float = Field(description="Required scenarios.")
    passed: float = Field(description="Required scenarios that passed.")
    finished_at: Optional[str] = Field(
        validation_alias="finishedAt", serialization_alias="finishedAt"
    )
    scenarios: List[RunQaScenario]
