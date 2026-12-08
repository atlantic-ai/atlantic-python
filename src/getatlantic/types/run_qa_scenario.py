from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .run_qa_evidence import RunQaEvidence

RunQaScenarioSuite = typing.Union[
    typing.Literal[
        "backend",
        "repository_acceptance",
        "browser_desktop",
        "browser_mobile",
        "ai_roundtrip",
        "android_native",
        "ios_native",
    ],
    typing.Any,
]

RunQaScenarioStatus = typing.Union[
    typing.Literal["pending", "running", "pass", "fail", "error", "skipped"], typing.Any
]

RunQaScenarioErrorClass = typing.Union[
    typing.Literal["product", "infrastructure", "configuration"], typing.Any
]


class RunQaScenario(BaseModel):
    """RunQaScenario

    :param id: id
    :type id: str
    :param key: The scenario's stable key within the run.
    :type key: str
    :param suite: What kind of test it is.
    :type suite: RunQaScenarioSuite
    :param repository: repository
    :type repository: str
    :param required: Whether the scenario has to pass for the run to pass.
    :type required: bool
    :param title: title
    :type title: str
    :param preconditions: preconditions
    :type preconditions: List[str]
    :param actions: actions
    :type actions: List[str]
    :param assertions: assertions
    :type assertions: List[str]
    :param authored_sha: The commit the scenario was tested on.
    :type authored_sha: str
    :param status: status
    :type status: RunQaScenarioStatus
    :param error_class: For a scenario that did not pass: whether the product, the test setup or the configuration was at fault.
    :type error_class: RunQaScenarioErrorClass
    :param summary: summary
    :type summary: str
    :param evidence: evidence
    :type evidence: List[RunQaEvidence]
    :param attempt: Which attempt this result is from, from 1.
    :type attempt: float
    :param started_at: started_at
    :type started_at: str
    :param finished_at: finished_at
    :type finished_at: str
    """

    id: str
    key: str = Field(description="The scenario's stable key within the run.")
    suite: RunQaScenarioSuite = Field(description="What kind of test it is.")
    repository: str
    required: bool = Field(
        description="Whether the scenario has to pass for the run to pass."
    )
    title: str
    preconditions: List[str]
    actions: List[str]
    assertions: List[str]
    authored_sha: str = Field(
        validation_alias="authoredSha",
        serialization_alias="authoredSha",
        description="The commit the scenario was tested on.",
    )
    status: RunQaScenarioStatus
    error_class: Optional[RunQaScenarioErrorClass] = Field(
        validation_alias="errorClass",
        serialization_alias="errorClass",
        description="For a scenario that did not pass: whether the product, the test setup or the configuration was at fault.",
    )
    summary: Optional[str]
    evidence: List[RunQaEvidence]
    attempt: float = Field(description="Which attempt this result is from, from 1.")
    started_at: Optional[str] = Field(
        validation_alias="startedAt", serialization_alias="startedAt"
    )
    finished_at: Optional[str] = Field(
        validation_alias="finishedAt", serialization_alias="finishedAt"
    )
