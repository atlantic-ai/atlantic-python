from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import Error, RepositoryAccess
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import AtlanticEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class RepositoriesClient(BaseService):
    """
    Fern-style resource client for RepositoriesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_repositories_config: SdkConfig = {}

    def set_list_repositories_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_repositories.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_repositories_config = config
        return self

    @property
    def with_raw_response(self) -> "RawRepositoriesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRepositoriesClient(self)

    @cast_models
    def list_repositories(
        self,
        *,
        organization_id: str,
        refresh: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RepositoryAccess:
        """
        The GitHub repositories the organization’s Atlantic GitHub App installations can access, as `owner/repo`, the form `targetRepos` takes in `POST /runs`. A run can work only on a repository listed here that the organization has also selected for Atlantic in its settings. Change which repositories an installation grants on GitHub, at `manageUrl`.

        Parameters
        ----------
        organization_id : str
            The organization whose repositories to list.

        refresh : typing.Optional[bool]
            Read the list from GitHub again instead of the cached one, for example right after changing access on GitHub. Only an owner or admin can ask for this.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RepositoryAccess
            The repositories the organization’s GitHub access grants.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.repositories.list_repositories(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            refresh=False,
        )
        """

        Validator(str).validate(organization_id, "organization_id")
        Validator(bool).is_optional().validate(refresh, "refresh")

        resolved_config = self._get_resolved_config(
            self._list_repositories_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/github/repos",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_query("organizationId", organization_id)
            .add_query("refresh", refresh)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RepositoryAccess,
            (
                None
                if response in (b"", "")
                else (
                    RepositoryAccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RepositoryAccess, response)
                )
            ),
        )


class RawRepositoriesClient:
    """
    Raw-response client for RepositoriesClient.

    Each method delegates to the matching :class:`RepositoriesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RepositoriesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_repositories(
        self,
        *,
        organization_id: str,
        refresh: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RepositoryAccess]:
        data = RepositoriesClient.list_repositories(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {k: v for k, v in {"refresh": refresh}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRepositoriesClient(RepositoriesClient):
    """
    Async wrapper for RepositoriesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRepositoriesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRepositoriesClient(self)

    def list_repositories(
        self,
        *,
        organization_id: str,
        refresh: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RepositoryAccess]:  # type: ignore[override]
        """
        The GitHub repositories the organization’s Atlantic GitHub App installations can access, as `owner/repo`, the form `targetRepos` takes in `POST /runs`. A run can work only on a repository listed here that the organization has also selected for Atlantic in its settings. Change which repositories an installation grants on GitHub, at `manageUrl`.

        Parameters
        ----------
        organization_id : str
            The organization whose repositories to list.

        refresh : typing.Optional[bool]
            Read the list from GitHub again instead of the cached one, for example right after changing access on GitHub. Only an owner or admin can ask for this.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RepositoryAccess
            The repositories the organization’s GitHub access grants.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.repositories.list_repositories(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                refresh=False,
            )


        asyncio.run(main())
        """
        return to_async(super().list_repositories)(
            organization_id=organization_id,
            **dict[str, Any](
                {k: v for k, v in {"refresh": refresh}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )


class AsyncRawRepositoriesClient:
    """
    Async raw-response client for AsyncRepositoriesClient.
    """

    def __init__(self, client: AsyncRepositoriesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_repositories(
        self,
        *,
        organization_id: str,
        refresh: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RepositoryAccess]:
        data = await AsyncRepositoriesClient.list_repositories(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {k: v for k, v in {"refresh": refresh}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
