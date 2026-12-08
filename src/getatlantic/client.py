import warnings
import requests
import logging
from typing import Any, Dict, Optional, TYPE_CHECKING, Union
from .net.environment import AtlanticEnvironment
from .services.utils.base_service import BaseService
from .net.sdk_config import SdkConfig, RetryConfig

if TYPE_CHECKING:
    from .core.httpx_session import HttpxSessionLike
    from .runs.client import RunsClient, AsyncRunsClient
    from .sessions.client import SessionsClient, AsyncSessionsClient
    from .rules.client import RulesClient, AsyncRulesClient
    from .skills.client import SkillsClient, AsyncSkillsClient
    from .wiki.client import WikiClient, AsyncWikiClient
    from .organizations.client import OrganizationsClient, AsyncOrganizationsClient
    from .repositories.client import RepositoriesClient, AsyncRepositoriesClient
    from .health.client import HealthClient, AsyncHealthClient


class Atlantic(BaseService):
    """
    Main SDK client for Atlantic (Fern nested resource layout).
    Exposes each top-level resource as a lazy accessor (`client.<resource>.method(...)`),
    threads a single configured transport down to every nested resource client, and binds
    any ungrouped (root) endpoints directly.
    """

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        api_key_header: str = "Authorization",
        base_url: Union[AtlanticEnvironment, str, None] = None,
        environment: Optional[AtlanticEnvironment] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
        timeout_ms: Optional[int] = None,
        http_client: Optional[requests.Session] = None,
        httpx_client: Optional[Any] = None,
        follow_redirects: bool = True,
        logger: Optional[logging.Logger] = None,
        retry: Optional["RetryConfig"] = None,
        stream_reconnection_enabled: Optional[bool] = None,
        max_stream_reconnection_attempts: Optional[int] = None,
    ):
        """Initializes the Atlantic SDK client."""
        if environment is not None and base_url is None:
            base_url = environment
        _resolved_url = (
            base_url.value if isinstance(base_url, AtlanticEnvironment) else base_url
        )
        super().__init__(
            base_url=_resolved_url,
            http_client=http_client,
            follow_redirects=follow_redirects,
            logger=logger,
        )
        self._runs: Any = None
        self._sessions: Any = None
        self._rules: Any = None
        self._skills: Any = None
        self._wiki: Any = None
        self._organizations: Any = None
        self._repositories: Any = None
        self._health: Any = None
        self.set_api_key(api_key, api_key_header)
        if httpx_client is not None:
            from .core.httpx_session import HttpxSession

            self.set_http_client(HttpxSession(httpx_client))
        self._custom_headers = headers
        self._given_base_url = base_url if isinstance(base_url, str) else None
        if headers:
            self.set_config(
                {
                    **self._service_config,
                    "additional_headers": {
                        **(self._service_config.get("additional_headers") or {}),
                        **headers,
                    },
                }
            )
        if timeout_ms is not None:
            warnings.warn(
                "`timeout_ms` is deprecated; use `timeout` (in seconds) instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            timeout = timeout_ms / 1000 if timeout is None else timeout
        if timeout is None:
            timeout = 60
        self.set_timeout(timeout)
        if retry is not None:
            self.set_retry(retry)
        if stream_reconnection_enabled is not None:
            self.set_config(
                {
                    **self._service_config,
                    "stream_reconnection_enabled": stream_reconnection_enabled,
                }
            )
        if max_stream_reconnection_attempts is not None:
            self.set_config(
                {
                    **self._service_config,
                    "max_stream_reconnection_attempts": max_stream_reconnection_attempts,
                }
            )

    def set_base_url(self, base_url: Union[AtlanticEnvironment, str]):
        """
        Sets the base URL for the whole SDK, including every resource client already built.

        Resource clients are built lazily and cached holding a COPY of the root's base URL, so the
        inherited setter -- which only rebinds the receiver -- left an already-materialised child
        routing to the old host. Switching environment after one call had built a child kept
        sending that child's requests to the previous server, silently and with no error. Each
        child forwards to its own sub-resources in turn.

        :param base_url: The base URL to be set, as a string or an AtlanticEnvironment enum member.
        :return: The SDK instance.
        """
        super().set_base_url(base_url)
        if self._runs is not None:
            self._runs.set_base_url(base_url)
        if self._sessions is not None:
            self._sessions.set_base_url(base_url)
        if self._rules is not None:
            self._rules.set_base_url(base_url)
        if self._skills is not None:
            self._skills.set_base_url(base_url)
        if self._wiki is not None:
            self._wiki.set_base_url(base_url)
        if self._organizations is not None:
            self._organizations.set_base_url(base_url)
        if self._repositories is not None:
            self._repositories.set_base_url(base_url)
        if self._health is not None:
            self._health.set_base_url(base_url)

        return self

    def set_config(self, config: SdkConfig):
        """
        Sets service-level configuration for the whole SDK, including every resource client
        already built.

        Resource clients are built lazily and cached holding a reference to the root's config, and
        both this setter and `set_retry` REBIND `_service_config` rather than mutating it -- so a
        caller who touched a resource before reconfiguring the root got a silently stale child.
        The root wins: last writer overwrites, the same rule `set_base_url` and `set_timeout`
        follow, which keeps the root and its resources in exact agreement. Narrower scopes are
        untouched, because method-level config (`set_<method>_config`) and per-call
        `request_options` live in their own attributes and are never overwritten by this. Each
        child forwards to its own sub-resources in turn.

        :param SdkConfig config: Configuration dictionary to override SDK-level defaults.
        :return: The SDK instance.
        """
        super().set_config(config)
        if self._runs is not None:
            self._runs.set_config(config)
        if self._sessions is not None:
            self._sessions.set_config(config)
        if self._rules is not None:
            self._rules.set_config(config)
        if self._skills is not None:
            self._skills.set_config(config)
        if self._wiki is not None:
            self._wiki.set_config(config)
        if self._organizations is not None:
            self._organizations.set_config(config)
        if self._repositories is not None:
            self._repositories.set_config(config)
        if self._health is not None:
            self._health.set_config(config)

        return self

    def set_timeout(self, timeout: float):
        """
        Sets the timeout for the whole SDK, including every resource client already built.

        Resource clients are built lazily and cached with a COPY of the root's timeout baked into
        their request handler, so the inherited setter -- which only rebinds the receiver and
        rebuilds the receiver's handler -- left an already-materialised child on the old timeout.

        :param float timeout: The timeout (in seconds) to be set.
        :return: The SDK instance.
        """
        super().set_timeout(timeout)
        if self._runs is not None:
            self._runs.set_timeout(timeout)
        if self._sessions is not None:
            self._sessions.set_timeout(timeout)
        if self._rules is not None:
            self._rules.set_timeout(timeout)
        if self._skills is not None:
            self._skills.set_timeout(timeout)
        if self._wiki is not None:
            self._wiki.set_timeout(timeout)
        if self._organizations is not None:
            self._organizations.set_timeout(timeout)
        if self._repositories is not None:
            self._repositories.set_timeout(timeout)
        if self._health is not None:
            self._health.set_timeout(timeout)

        return self

    def set_http_client(self, http_client: Optional["HttpxSessionLike"]):
        """
        Sets a custom HTTP client for the whole SDK, including every resource client already
        built.

        Resource clients are built lazily and cached with a COPY of the root's http_client baked
        into their request handler, so the inherited setter -- which only rebinds the receiver and
        rebuilds the receiver's handler -- left an already-materialised child on the old client.

        :param http_client: A requests.Session-compatible client, used as-is. Pass None to fall
            back to the module-level requests API.
        :return: The SDK instance.
        """
        super().set_http_client(http_client)
        if self._runs is not None:
            self._runs.set_http_client(http_client)
        if self._sessions is not None:
            self._sessions.set_http_client(http_client)
        if self._rules is not None:
            self._rules.set_http_client(http_client)
        if self._skills is not None:
            self._skills.set_http_client(http_client)
        if self._wiki is not None:
            self._wiki.set_http_client(http_client)
        if self._organizations is not None:
            self._organizations.set_http_client(http_client)
        if self._repositories is not None:
            self._repositories.set_http_client(http_client)
        if self._health is not None:
            self._health.set_http_client(http_client)

        return self

    def set_follow_redirects(self, follow_redirects: bool):
        """
        Sets whether HTTP redirects (3xx responses) are followed automatically, for the whole
        SDK, including every resource client already built.

        :param bool follow_redirects: False to return a 3xx response as-is instead of following it.
        :return: The SDK instance.
        """
        super().set_follow_redirects(follow_redirects)
        if self._runs is not None:
            self._runs.set_follow_redirects(follow_redirects)
        if self._sessions is not None:
            self._sessions.set_follow_redirects(follow_redirects)
        if self._rules is not None:
            self._rules.set_follow_redirects(follow_redirects)
        if self._skills is not None:
            self._skills.set_follow_redirects(follow_redirects)
        if self._wiki is not None:
            self._wiki.set_follow_redirects(follow_redirects)
        if self._organizations is not None:
            self._organizations.set_follow_redirects(follow_redirects)
        if self._repositories is not None:
            self._repositories.set_follow_redirects(follow_redirects)
        if self._health is not None:
            self._health.set_follow_redirects(follow_redirects)

        return self

    def set_logging(self, logger: Optional[logging.Logger]):
        """
        Sets the logger requests/responses are written to, for the whole SDK, including every
        resource client already built.

        :param logger: A standard library logger. Pass None (the default) to disable logging.
            Authorization and Cookie header values are always redacted from logged output.
        :return: The SDK instance.
        """
        super().set_logging(logger)
        if self._runs is not None:
            self._runs.set_logging(logger)
        if self._sessions is not None:
            self._sessions.set_logging(logger)
        if self._rules is not None:
            self._rules.set_logging(logger)
        if self._skills is not None:
            self._skills.set_logging(logger)
        if self._wiki is not None:
            self._wiki.set_logging(logger)
        if self._organizations is not None:
            self._organizations.set_logging(logger)
        if self._repositories is not None:
            self._repositories.set_logging(logger)
        if self._health is not None:
            self._health.set_logging(logger)

        return self

    def set_api_key(self, api_key: Optional[str], api_key_header="Authorization"):
        """
        Sets the api key and the api key header for the whole SDK, including every resource client
        already built.

        A child is constructed with a COPY of the root's default headers and is then cached, so
        the inherited setter -- which only mutates the receiver's own headers -- left an
        already-materialised child on the old key. Each child forwards to its own sub-resources in
        turn.

        :return: The SDK instance.
        """
        super().set_api_key(api_key, api_key_header)
        if self._runs is not None:
            self._runs.set_api_key(api_key, api_key_header)
        if self._sessions is not None:
            self._sessions.set_api_key(api_key, api_key_header)
        if self._rules is not None:
            self._rules.set_api_key(api_key, api_key_header)
        if self._skills is not None:
            self._skills.set_api_key(api_key, api_key_header)
        if self._wiki is not None:
            self._wiki.set_api_key(api_key, api_key_header)
        if self._organizations is not None:
            self._organizations.set_api_key(api_key, api_key_header)
        if self._repositories is not None:
            self._repositories.set_api_key(api_key, api_key_header)
        if self._health is not None:
            self._health.set_api_key(api_key, api_key_header)

        return self

    @property
    def runs(self) -> "RunsClient":
        """Lazily construct and return the runs resource client."""
        if self._runs is None:
            from .runs.client import RunsClient

            _child = RunsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._runs = _child
        return self._runs

    @property
    def sessions(self) -> "SessionsClient":
        """Lazily construct and return the sessions resource client."""
        if self._sessions is None:
            from .sessions.client import SessionsClient

            _child = SessionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._sessions = _child
        return self._sessions

    @property
    def rules(self) -> "RulesClient":
        """Lazily construct and return the rules resource client."""
        if self._rules is None:
            from .rules.client import RulesClient

            _child = RulesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._rules = _child
        return self._rules

    @property
    def skills(self) -> "SkillsClient":
        """Lazily construct and return the skills resource client."""
        if self._skills is None:
            from .skills.client import SkillsClient

            _child = SkillsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._skills = _child
        return self._skills

    @property
    def wiki(self) -> "WikiClient":
        """Lazily construct and return the wiki resource client."""
        if self._wiki is None:
            from .wiki.client import WikiClient

            _child = WikiClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._wiki = _child
        return self._wiki

    @property
    def organizations(self) -> "OrganizationsClient":
        """Lazily construct and return the organizations resource client."""
        if self._organizations is None:
            from .organizations.client import OrganizationsClient

            _child = OrganizationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._organizations = _child
        return self._organizations

    @property
    def repositories(self) -> "RepositoriesClient":
        """Lazily construct and return the repositories resource client."""
        if self._repositories is None:
            from .repositories.client import RepositoriesClient

            _child = RepositoriesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._repositories = _child
        return self._repositories

    @property
    def health(self) -> "HealthClient":
        """Lazily construct and return the health resource client."""
        if self._health is None:
            from .health.client import HealthClient

            _child = HealthClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._health = _child
        return self._health

    @property
    def with_raw_response(self) -> "RawAtlantic":
        """
        Returns a raw-response client whose methods mirror this client's ROOT endpoints but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of the bare
        deserialized body. Resource clients expose their own `with_raw_response`.
        """
        return RawAtlantic(self)


class RawAtlantic:
    """
    Raw-response client for Atlantic's root endpoints.

    Each method delegates to the matching :class:`Atlantic` method and wraps the result in an
    ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and ``.headers``.
    A fully-grouped spec binds nothing to the root, so this is then a bare shell and the endpoints
    are reached through each resource client's own raw client.
    """

    def __init__(self, client: Atlantic):
        self._client = client


class AsyncAtlantic(Atlantic):
    """
    Async SDK client for Atlantic. Mirrors the sync client with awaitable endpoints and async
    resource accessors.
    """

    @property
    def runs(self) -> "AsyncRunsClient":
        """Lazily construct and return the async runs resource client."""
        if self._runs is None:
            from .runs.client import AsyncRunsClient

            _child = AsyncRunsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._runs = _child
        return self._runs

    @property
    def sessions(self) -> "AsyncSessionsClient":
        """Lazily construct and return the async sessions resource client."""
        if self._sessions is None:
            from .sessions.client import AsyncSessionsClient

            _child = AsyncSessionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._sessions = _child
        return self._sessions

    @property
    def rules(self) -> "AsyncRulesClient":
        """Lazily construct and return the async rules resource client."""
        if self._rules is None:
            from .rules.client import AsyncRulesClient

            _child = AsyncRulesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._rules = _child
        return self._rules

    @property
    def skills(self) -> "AsyncSkillsClient":
        """Lazily construct and return the async skills resource client."""
        if self._skills is None:
            from .skills.client import AsyncSkillsClient

            _child = AsyncSkillsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._skills = _child
        return self._skills

    @property
    def wiki(self) -> "AsyncWikiClient":
        """Lazily construct and return the async wiki resource client."""
        if self._wiki is None:
            from .wiki.client import AsyncWikiClient

            _child = AsyncWikiClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._wiki = _child
        return self._wiki

    @property
    def organizations(self) -> "AsyncOrganizationsClient":
        """Lazily construct and return the async organizations resource client."""
        if self._organizations is None:
            from .organizations.client import AsyncOrganizationsClient

            _child = AsyncOrganizationsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._organizations = _child
        return self._organizations

    @property
    def repositories(self) -> "AsyncRepositoriesClient":
        """Lazily construct and return the async repositories resource client."""
        if self._repositories is None:
            from .repositories.client import AsyncRepositoriesClient

            _child = AsyncRepositoriesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._repositories = _child
        return self._repositories

    @property
    def health(self) -> "AsyncHealthClient":
        """Lazily construct and return the async health resource client."""
        if self._health is None:
            from .health.client import AsyncHealthClient

            _child = AsyncHealthClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._health = _child
        return self._health

    @property
    def with_raw_response(self) -> "AsyncRawAtlantic":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this client's ROOT endpoints but
        return ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAtlantic(self)


class AsyncRawAtlantic:
    """
    Async raw-response client for AsyncAtlantic's root endpoints.
    """

    def __init__(self, client: AsyncAtlantic):
        self._client = client
