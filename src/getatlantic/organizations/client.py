from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import Error, Organization
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import AtlanticEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class OrganizationsClient(BaseService):
    """
    Fern-style resource client for OrganizationsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_organizations_config: SdkConfig = {}

    def set_list_organizations_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_organizations.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_organizations_config = config
        return self

    @property
    def with_raw_response(self) -> "RawOrganizationsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawOrganizationsClient(self)

    @cast_models
    def list_organizations(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> List[Organization]:
        """
        The organizations the key can act in, oldest membership first. Send an organization’s `id` as `organizationId` on the other routes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Organization]
            The organizations.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.organizations.list_organizations()
        """

        resolved_config = self._get_resolved_config(
            self._list_organizations_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/organizations",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[Organization],
            (
                [
                    Organization.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[Organization], (response if isinstance(response, list) else [])
                )
            ),
        )


class RawOrganizationsClient:
    """
    Raw-response client for OrganizationsClient.

    Each method delegates to the matching :class:`OrganizationsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: OrganizationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_organizations(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[Organization]]:
        data = OrganizationsClient.list_organizations(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncOrganizationsClient(OrganizationsClient):
    """
    Async wrapper for OrganizationsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawOrganizationsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawOrganizationsClient(self)

    def list_organizations(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[Organization]]:  # type: ignore[override]
        """
        The organizations the key can act in, oldest membership first. Send an organization’s `id` as `organizationId` on the other routes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Organization]
            The organizations.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.organizations.list_organizations()


        asyncio.run(main())
        """
        return to_async(super().list_organizations)(request_options=request_options)


class AsyncRawOrganizationsClient:
    """
    Async raw-response client for AsyncOrganizationsClient.
    """

    def __init__(self, client: AsyncOrganizationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_organizations(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[Organization]]:
        data = await AsyncOrganizationsClient.list_organizations(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
