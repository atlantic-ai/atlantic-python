from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .rule_conditions import RuleConditions

RuleCapability = typing.Union[
    typing.Literal["auto", "low", "medium", "high", "max"], typing.Any
]


class Rule(BaseModel):
    """Rule

    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param enabled: A disabled rule applies to no new run and merges nothing.
    :type enabled: bool
    :param conditions: conditions
    :type conditions: RuleConditions
    :param instructions: Given to every matching run as an instruction.
    :type instructions: str
    :param auto_merge: Merge the pull requests of matching runs that succeed, once every check passes, for as long as the rule stays enabled with auto-merge on.
    :type auto_merge: bool
    :param required_checks: Check or status names that must also be present and passing before an automatic merge.
    :type required_checks: List[str]
    :param auto_merge_since: Since when the rule merges: a pull request opened earlier is left for a person. Set again when auto-merge is turned on or its conditions or required checks change. Null while auto-merge is off.
    :type auto_merge_since: str
    :param capability: The tier a matching run starts at when nobody chose one. `auto` lets the run size the problem itself. When several matching rules name one, the highest tier wins.
    :type capability: RuleCapability
    :param created_by_user_id: created_by_user_id
    :type created_by_user_id: str
    :param created_at: created_at
    :type created_at: str
    :param updated_at: updated_at
    :type updated_at: str
    """

    id: str
    name: str
    enabled: bool = Field(
        description="A disabled rule applies to no new run and merges nothing."
    )
    conditions: RuleConditions
    instructions: Optional[str] = Field(
        description="Given to every matching run as an instruction."
    )
    auto_merge: bool = Field(
        validation_alias="autoMerge",
        serialization_alias="autoMerge",
        description="Merge the pull requests of matching runs that succeed, once every check passes, for as long as the rule stays enabled with auto-merge on.",
    )
    required_checks: List[str] = Field(
        validation_alias="requiredChecks",
        serialization_alias="requiredChecks",
        description="Check or status names that must also be present and passing before an automatic merge.",
    )
    auto_merge_since: Optional[str] = Field(
        validation_alias="autoMergeSince",
        serialization_alias="autoMergeSince",
        description="Since when the rule merges: a pull request opened earlier is left for a person. Set again when auto-merge is turned on or its conditions or required checks change. Null while auto-merge is off.",
    )
    capability: Optional[RuleCapability] = Field(
        description="The tier a matching run starts at when nobody chose one. `auto` lets the run size the problem itself. When several matching rules name one, the highest tier wins."
    )
    created_by_user_id: str = Field(
        validation_alias="createdByUserId", serialization_alias="createdByUserId"
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    updated_at: str = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
