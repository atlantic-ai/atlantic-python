from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .factory_rule_conditions_dto import FactoryRuleConditionsDto

UpdateFactoryRuleDtoCapability = typing.Union[
    typing.Literal["auto", "low", "medium", "high", "max"], typing.Any
]


class UpdateFactoryRuleDto(BaseModel):
    """UpdateFactoryRuleDto

    :param organization_id: The organization the rule belongs to.
    :type organization_id: str
    :param name: What the rule is called., defaults to None
    :type name: str, optional
    :param enabled: A disabled rule applies to no new run. A new rule starts enabled., defaults to None
    :type enabled: bool, optional
    :param conditions: conditions, defaults to None
    :type conditions: FactoryRuleConditionsDto, optional
    :param instructions: Given to every matching run as an instruction. `null` clears it., defaults to None
    :type instructions: str, optional
    :param auto_merge: Merge matching runs' pull requests once every check passes., defaults to None
    :type auto_merge: bool, optional
    :param required_checks: Check or status names that must also be present and passing to merge., defaults to None
    :type required_checks: List[str], optional
    :param capability: The tier a matching run starts at when nobody chose one; `auto` lets the run size the problem. `null` clears it., defaults to None
    :type capability: UpdateFactoryRuleDtoCapability, optional
    """

    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="The organization the rule belongs to.",
    )
    name: Optional[str] = Field(default=None, description="What the rule is called.")
    enabled: Optional[bool] = Field(
        default=None,
        description="A disabled rule applies to no new run. A new rule starts enabled.",
    )
    conditions: Optional[FactoryRuleConditionsDto] = Field(default=None)
    instructions: Optional[str] = Field(
        default=None,
        description="Given to every matching run as an instruction. `null` clears it.",
    )
    auto_merge: Optional[bool] = Field(
        validation_alias="autoMerge",
        serialization_alias="autoMerge",
        default=None,
        description="Merge matching runs' pull requests once every check passes.",
    )
    required_checks: Optional[List[str]] = Field(
        validation_alias="requiredChecks",
        serialization_alias="requiredChecks",
        default=None,
        description="Check or status names that must also be present and passing to merge.",
    )
    capability: Optional[UpdateFactoryRuleDtoCapability] = Field(
        default=None,
        description="The tier a matching run starts at when nobody chose one; `auto` lets the run size the problem. `null` clears it.",
    )
