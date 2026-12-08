from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import (
    CreateFactoryRuleDto,
    CreateFactoryRuleDtoCapability,
    DeletedRule,
    Error,
    FactoryRuleConditionsDto,
    Rule,
    UpdateFactoryRuleDto,
    UpdateFactoryRuleDtoCapability,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import AtlanticEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class RulesClient(BaseService):
    """
    Fern-style resource client for RulesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_rules_config: SdkConfig = {}
        self._create_rule_config: SdkConfig = {}
        self._update_rule_config: SdkConfig = {}
        self._delete_rule_config: SdkConfig = {}

    def set_list_rules_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_rules.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_rules_config = config
        return self

    def set_create_rule_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create_rule.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_rule_config = config
        return self

    def set_update_rule_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update_rule.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_rule_config = config
        return self

    def set_delete_rule_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete_rule.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_rule_config = config
        return self

    @property
    def with_raw_response(self) -> "RawRulesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRulesClient(self)

    @cast_models
    def list_rules(
        self, *, organization_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[Rule]:
        """
        list_rules

        Parameters
        ----------
        organization_id : str
            The organization the rule belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Rule]
            The organization's rules, oldest first.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.rules.list_rules(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._list_rules_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/rules",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_query("organizationId", organization_id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[Rule],
            (
                [
                    Rule.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[Rule], (response if isinstance(response, list) else [])
                )
            ),
        )

    @cast_models
    def create_rule(
        self,
        *,
        name: str,
        organization_id: str,
        enabled: Optional[bool] = SENTINEL,
        conditions: Optional[FactoryRuleConditionsDto] = SENTINEL,
        instructions: Union[str, None] = SENTINEL,
        auto_merge: Optional[bool] = SENTINEL,
        required_checks: Optional[List[str]] = SENTINEL,
        capability: Union[CreateFactoryRuleDtoCapability, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Rule:
        """
        A rule changes what the runs its conditions match do: it gives them instructions, merges their pull requests once checks pass (`autoMerge`), or sets the tier they start at (`capability`). It must do at least one of these. An auto-merge rule must name at least one source, label or repository, and needs an owner or admin. Repositories must be ones the organization works on.

        Parameters
        ----------
        name : str
            What the rule is called.

        organization_id : str
            The organization the rule belongs to.

        enabled : typing.Optional[bool]
            A disabled rule applies to no new run. A new rule starts enabled.

        conditions : typing.Optional[FactoryRuleConditionsDto]

        instructions : typing.Optional[str]
            Given to every matching run as an instruction. `null` clears it.

        auto_merge : typing.Optional[bool]
            Merge matching runs' pull requests once every check passes.

        required_checks : typing.Optional[typing.Sequence[str]]
            Check or status names that must also be present and passing to merge.

        capability : typing.Optional[CreateFactoryRuleDtoCapability]
            The tier a matching run starts at when nobody chose one; `auto` lets the
            run size the problem. `null` clears it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            The new rule.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.rules.create_rule(
            name="name",
            organization_id="5f95a2c8-abdb-4343-afb8-945458463acf",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_rule_config, request_options
        )

        request_body = CreateFactoryRuleDto(
            name=name,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "enabled": enabled,
                        "conditions": conditions,
                        "instructions": instructions,
                        "auto_merge": auto_merge,
                        "required_checks": required_checks,
                        "capability": capability,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateFactoryRuleDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/rules",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            Rule,
            (
                None
                if response in (b"", "")
                else (
                    Rule.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Rule, response)
                )
            ),
        )

    @cast_models
    def update_rule(
        self,
        id: str,
        *,
        organization_id: str,
        name: Optional[str] = SENTINEL,
        enabled: Optional[bool] = SENTINEL,
        conditions: Optional[FactoryRuleConditionsDto] = SENTINEL,
        instructions: Union[str, None] = SENTINEL,
        auto_merge: Optional[bool] = SENTINEL,
        required_checks: Optional[List[str]] = SENTINEL,
        capability: Union[UpdateFactoryRuleDtoCapability, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Rule:
        """
        Fields you leave out keep their value; `conditions` and `requiredChecks`, when sent, replace the whole value. Changing an auto-merge rule, or turning auto-merge on, needs an owner or admin.

        Parameters
        ----------
        id : str
            The rule id.

        organization_id : str
            The organization the rule belongs to.

        name : typing.Optional[str]
            What the rule is called.

        enabled : typing.Optional[bool]
            A disabled rule applies to no new run. A new rule starts enabled.

        conditions : typing.Optional[FactoryRuleConditionsDto]

        instructions : typing.Optional[str]
            Given to every matching run as an instruction. `null` clears it.

        auto_merge : typing.Optional[bool]
            Merge matching runs' pull requests once every check passes.

        required_checks : typing.Optional[typing.Sequence[str]]
            Check or status names that must also be present and passing to merge.

        capability : typing.Optional[UpdateFactoryRuleDtoCapability]
            The tier a matching run starts at when nobody chose one; `auto` lets the
            run size the problem. `null` clears it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            The updated rule.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.rules.update_rule(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="5f95a2c8-abdb-4343-afb8-945458463acf",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._update_rule_config, request_options
        )

        request_body = UpdateFactoryRuleDto(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "enabled": enabled,
                        "conditions": conditions,
                        "instructions": instructions,
                        "auto_merge": auto_merge,
                        "required_checks": required_checks,
                        "capability": capability,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpdateFactoryRuleDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/rules/{{id}}",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("PATCH")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            Rule,
            (
                None
                if response in (b"", "")
                else (
                    Rule.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Rule, response)
                )
            ),
        )

    @cast_models
    def delete_rule(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> DeletedRule:
        """
        Runs that already started keep its instructions and tier; it no longer merges their pull requests. Deleting an auto-merge rule needs an owner or admin.

        Parameters
        ----------
        id : str
            The rule id.

        organization_id : str
            The organization the rule belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedRule
            The rule that was deleted.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.rules.delete_rule(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._delete_rule_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/rules/{{id}}",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_query("organizationId", organization_id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            DeletedRule,
            (
                None
                if response in (b"", "")
                else (
                    DeletedRule.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(DeletedRule, response)
                )
            ),
        )


class RawRulesClient:
    """
    Raw-response client for RulesClient.

    Each method delegates to the matching :class:`RulesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RulesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_rules(
        self, *, organization_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[Rule]]:
        data = RulesClient.list_rules(
            self._client,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create_rule(
        self,
        *,
        name: str,
        organization_id: str,
        enabled: Optional[bool] = SENTINEL,
        conditions: Optional[FactoryRuleConditionsDto] = SENTINEL,
        instructions: Union[str, None] = SENTINEL,
        auto_merge: Optional[bool] = SENTINEL,
        required_checks: Optional[List[str]] = SENTINEL,
        capability: Union[CreateFactoryRuleDtoCapability, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        data = RulesClient.create_rule(
            self._client,
            name=name,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "enabled": enabled,
                        "conditions": conditions,
                        "instructions": instructions,
                        "auto_merge": auto_merge,
                        "required_checks": required_checks,
                        "capability": capability,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def update_rule(
        self,
        id: str,
        *,
        organization_id: str,
        name: Optional[str] = SENTINEL,
        enabled: Optional[bool] = SENTINEL,
        conditions: Optional[FactoryRuleConditionsDto] = SENTINEL,
        instructions: Union[str, None] = SENTINEL,
        auto_merge: Optional[bool] = SENTINEL,
        required_checks: Optional[List[str]] = SENTINEL,
        capability: Union[UpdateFactoryRuleDtoCapability, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        data = RulesClient.update_rule(
            self._client,
            id,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "enabled": enabled,
                        "conditions": conditions,
                        "instructions": instructions,
                        "auto_merge": auto_merge,
                        "required_checks": required_checks,
                        "capability": capability,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete_rule(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DeletedRule]:
        data = RulesClient.delete_rule(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRulesClient(RulesClient):
    """
    Async wrapper for RulesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRulesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRulesClient(self)

    def list_rules(
        self, *, organization_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[Rule]]:  # type: ignore[override]
        """
        list_rules

        Parameters
        ----------
        organization_id : str
            The organization the rule belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Rule]
            The organization's rules, oldest first.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.rules.list_rules(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().list_rules)(
            organization_id=organization_id, request_options=request_options
        )

    def create_rule(
        self,
        *,
        name: str,
        organization_id: str,
        enabled: Optional[bool] = SENTINEL,
        conditions: Optional[FactoryRuleConditionsDto] = SENTINEL,
        instructions: Union[str, None] = SENTINEL,
        auto_merge: Optional[bool] = SENTINEL,
        required_checks: Optional[List[str]] = SENTINEL,
        capability: Union[CreateFactoryRuleDtoCapability, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Rule]:  # type: ignore[override]
        """
        A rule changes what the runs its conditions match do: it gives them instructions, merges their pull requests once checks pass (`autoMerge`), or sets the tier they start at (`capability`). It must do at least one of these. An auto-merge rule must name at least one source, label or repository, and needs an owner or admin. Repositories must be ones the organization works on.

        Parameters
        ----------
        name : str
            What the rule is called.

        organization_id : str
            The organization the rule belongs to.

        enabled : typing.Optional[bool]
            A disabled rule applies to no new run. A new rule starts enabled.

        conditions : typing.Optional[FactoryRuleConditionsDto]

        instructions : typing.Optional[str]
            Given to every matching run as an instruction. `null` clears it.

        auto_merge : typing.Optional[bool]
            Merge matching runs' pull requests once every check passes.

        required_checks : typing.Optional[typing.Sequence[str]]
            Check or status names that must also be present and passing to merge.

        capability : typing.Optional[CreateFactoryRuleDtoCapability]
            The tier a matching run starts at when nobody chose one; `auto` lets the
            run size the problem. `null` clears it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            The new rule.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.rules.create_rule(
                name="name",
                organization_id="5f95a2c8-abdb-4343-afb8-945458463acf",
            )


        asyncio.run(main())
        """
        return to_async(super().create_rule)(
            name=name,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "enabled": enabled,
                        "conditions": conditions,
                        "instructions": instructions,
                        "auto_merge": auto_merge,
                        "required_checks": required_checks,
                        "capability": capability,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def update_rule(
        self,
        id: str,
        *,
        organization_id: str,
        name: Optional[str] = SENTINEL,
        enabled: Optional[bool] = SENTINEL,
        conditions: Optional[FactoryRuleConditionsDto] = SENTINEL,
        instructions: Union[str, None] = SENTINEL,
        auto_merge: Optional[bool] = SENTINEL,
        required_checks: Optional[List[str]] = SENTINEL,
        capability: Union[UpdateFactoryRuleDtoCapability, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Rule]:  # type: ignore[override]
        """
        Fields you leave out keep their value; `conditions` and `requiredChecks`, when sent, replace the whole value. Changing an auto-merge rule, or turning auto-merge on, needs an owner or admin.

        Parameters
        ----------
        id : str
            The rule id.

        organization_id : str
            The organization the rule belongs to.

        name : typing.Optional[str]
            What the rule is called.

        enabled : typing.Optional[bool]
            A disabled rule applies to no new run. A new rule starts enabled.

        conditions : typing.Optional[FactoryRuleConditionsDto]

        instructions : typing.Optional[str]
            Given to every matching run as an instruction. `null` clears it.

        auto_merge : typing.Optional[bool]
            Merge matching runs' pull requests once every check passes.

        required_checks : typing.Optional[typing.Sequence[str]]
            Check or status names that must also be present and passing to merge.

        capability : typing.Optional[UpdateFactoryRuleDtoCapability]
            The tier a matching run starts at when nobody chose one; `auto` lets the
            run size the problem. `null` clears it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Rule
            The updated rule.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.rules.update_rule(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="5f95a2c8-abdb-4343-afb8-945458463acf",
            )


        asyncio.run(main())
        """
        return to_async(super().update_rule)(
            id,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "enabled": enabled,
                        "conditions": conditions,
                        "instructions": instructions,
                        "auto_merge": auto_merge,
                        "required_checks": required_checks,
                        "capability": capability,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete_rule(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[DeletedRule]:  # type: ignore[override]
        """
        Runs that already started keep its instructions and tier; it no longer merges their pull requests. Deleting an auto-merge rule needs an owner or admin.

        Parameters
        ----------
        id : str
            The rule id.

        organization_id : str
            The organization the rule belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeletedRule
            The rule that was deleted.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.rules.delete_rule(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().delete_rule)(
            id, organization_id=organization_id, request_options=request_options
        )


class AsyncRawRulesClient:
    """
    Async raw-response client for AsyncRulesClient.
    """

    def __init__(self, client: AsyncRulesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_rules(
        self, *, organization_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[Rule]]:
        data = await AsyncRulesClient.list_rules(
            self._client,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create_rule(
        self,
        *,
        name: str,
        organization_id: str,
        enabled: Optional[bool] = SENTINEL,
        conditions: Optional[FactoryRuleConditionsDto] = SENTINEL,
        instructions: Union[str, None] = SENTINEL,
        auto_merge: Optional[bool] = SENTINEL,
        required_checks: Optional[List[str]] = SENTINEL,
        capability: Union[CreateFactoryRuleDtoCapability, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        data = await AsyncRulesClient.create_rule(
            self._client,
            name=name,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "enabled": enabled,
                        "conditions": conditions,
                        "instructions": instructions,
                        "auto_merge": auto_merge,
                        "required_checks": required_checks,
                        "capability": capability,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def update_rule(
        self,
        id: str,
        *,
        organization_id: str,
        name: Optional[str] = SENTINEL,
        enabled: Optional[bool] = SENTINEL,
        conditions: Optional[FactoryRuleConditionsDto] = SENTINEL,
        instructions: Union[str, None] = SENTINEL,
        auto_merge: Optional[bool] = SENTINEL,
        required_checks: Optional[List[str]] = SENTINEL,
        capability: Union[UpdateFactoryRuleDtoCapability, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Rule]:
        data = await AsyncRulesClient.update_rule(
            self._client,
            id,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "name": name,
                        "enabled": enabled,
                        "conditions": conditions,
                        "instructions": instructions,
                        "auto_merge": auto_merge,
                        "required_checks": required_checks,
                        "capability": capability,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete_rule(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[DeletedRule]:
        data = await AsyncRulesClient.delete_rule(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
