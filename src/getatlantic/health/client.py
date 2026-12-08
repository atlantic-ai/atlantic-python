from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import Error, Health
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import AtlanticEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class HealthClient(BaseService):
    """
    Fern-style resource client for HealthClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._check_that_api_is_up_config: SdkConfig = {}

    def set_check_that_api_is_up_config(self, config: SdkConfig):
        """
        Sets method-level configuration for check_that_api_is_up.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._check_that_api_is_up_config = config
        return self

    @property
    def with_raw_response(self) -> "RawHealthClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawHealthClient(self)

    @cast_models
    def check_that_api_is_up(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Health:
        """
        check_that_api_is_up

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Health
            The API is up.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic()
        client.health.check_that_api_is_up()
        """

        resolved_config = self._get_resolved_config(
            self._check_that_api_is_up_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/health",
                [],
                resolved_config,
            )
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            Health,
            (
                None
                if response in (b"", "")
                else (
                    Health.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Health, response)
                )
            ),
        )


class RawHealthClient:
    """
    Raw-response client for HealthClient.

    Each method delegates to the matching :class:`HealthClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: HealthClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def check_that_api_is_up(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Health]:
        data = HealthClient.check_that_api_is_up(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncHealthClient(HealthClient):
    """
    Async wrapper for HealthClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawHealthClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawHealthClient(self)

    def check_that_api_is_up(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[Health]:  # type: ignore[override]
        """
        check_that_api_is_up

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Health
            The API is up.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic()


        async def main() -> None:
            await client.health.check_that_api_is_up()


        asyncio.run(main())
        """
        return to_async(super().check_that_api_is_up)(request_options=request_options)


class AsyncRawHealthClient:
    """
    Async raw-response client for AsyncHealthClient.
    """

    def __init__(self, client: AsyncHealthClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def check_that_api_is_up(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Health]:
        data = await AsyncHealthClient.check_that_api_is_up(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
