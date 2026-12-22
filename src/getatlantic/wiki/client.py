from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import (
    CorrectFactoryWikiDto,
    DeactivateFactoryWikiDto,
    DeleteFactoryWikiDto,
    DeleteFactoryWikiDtoConfirmation,
    Error,
    GenerateFactoryDeepWikiDto,
    ListWikiEntriesRequestDirection,
    ListWikiEntriesRequestKind,
    ListWikiEntriesRequestScope,
    ListWikiEntriesRequestSort,
    ListWikiEntriesRequestSource,
    ListWikiEntriesRequestStatus,
    PromoteFactoryWikiDto,
    RepositoryWiki,
    RepositoryWikiGeneration,
    RepositoryWikiList,
    WikiEntryDeleted,
    WikiEntryDetail,
    WikiEntryList,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import AtlanticEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class WikiClient(BaseService):
    """
    Fern-style resource client for WikiClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_wiki_entries_config: SdkConfig = {}
        self._get_wiki_entry_config: SdkConfig = {}
        self._delete_wiki_entry_config: SdkConfig = {}
        self._correct_wiki_entry_config: SdkConfig = {}
        self._deactivate_wiki_entry_config: SdkConfig = {}
        self._apply_wiki_entry_to_every_repository_config: SdkConfig = {}
        self._list_repository_wikis_config: SdkConfig = {}
        self._get_repository_wiki_config: SdkConfig = {}
        self._generate_repository_wiki_config: SdkConfig = {}

    def set_list_wiki_entries_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_wiki_entries.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_wiki_entries_config = config
        return self

    def set_get_wiki_entry_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_wiki_entry.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_wiki_entry_config = config
        return self

    def set_delete_wiki_entry_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete_wiki_entry.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_wiki_entry_config = config
        return self

    def set_correct_wiki_entry_config(self, config: SdkConfig):
        """
        Sets method-level configuration for correct_wiki_entry.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._correct_wiki_entry_config = config
        return self

    def set_deactivate_wiki_entry_config(self, config: SdkConfig):
        """
        Sets method-level configuration for deactivate_wiki_entry.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._deactivate_wiki_entry_config = config
        return self

    def set_apply_wiki_entry_to_every_repository_config(self, config: SdkConfig):
        """
        Sets method-level configuration for apply_wiki_entry_to_every_repository.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._apply_wiki_entry_to_every_repository_config = config
        return self

    def set_list_repository_wikis_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_repository_wikis.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_repository_wikis_config = config
        return self

    def set_get_repository_wiki_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_repository_wiki.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_repository_wiki_config = config
        return self

    def set_generate_repository_wiki_config(self, config: SdkConfig):
        """
        Sets method-level configuration for generate_repository_wiki.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._generate_repository_wiki_config = config
        return self

    @property
    def with_raw_response(self) -> "RawWikiClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawWikiClient(self)

    @cast_models
    def list_wiki_entries(
        self,
        *,
        organization_id: str,
        page: Optional[float] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        sort: Optional[ListWikiEntriesRequestSort] = SENTINEL,
        direction: Optional[ListWikiEntriesRequestDirection] = SENTINEL,
        search: Optional[str] = SENTINEL,
        repository: Optional[str] = SENTINEL,
        scope: Optional[ListWikiEntriesRequestScope] = SENTINEL,
        kind: Optional[ListWikiEntriesRequestKind] = SENTINEL,
        source: Optional[ListWikiEntriesRequestSource] = SENTINEL,
        status: Optional[ListWikiEntriesRequestStatus] = SENTINEL,
        run_id: Optional[str] = SENTINEL,
        ids: Optional[List[str]] = SENTINEL,
        min_confidence: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> WikiEntryList:
        """
        The entries Atlantic has learned about the organization’s repositories, from its GitHub and Linear activity and from its own runs, plus the ones people wrote. Filter, sort and page through them; by default the most recently used come first.

        Parameters
        ----------
        organization_id : str
            The organization whose wiki to list.

        page : typing.Optional[float]
            Which page to return.

        limit : typing.Optional[float]
            Entries per page.

        sort : typing.Optional[ListWikiEntriesRequestSort]
            What to order the entries by.

        direction : typing.Optional[ListWikiEntriesRequestDirection]
            Sort order.

        search : typing.Optional[str]
            Words to look for in the entries' text.

        repository : typing.Optional[str]
            Only entries for this repository, as `owner/repo`.

        scope : typing.Optional[ListWikiEntriesRequestScope]
            Only repository-scoped or only organization-wide entries.

        kind : typing.Optional[ListWikiEntriesRequestKind]
            Only facts or only lessons.

        source : typing.Optional[ListWikiEntriesRequestSource]
            Only entries that first came from this source.

        status : typing.Optional[ListWikiEntriesRequestStatus]
            Only entries in this status.

        run_id : typing.Optional[str]
            Only entries this run used.

        ids : typing.Optional[typing.Sequence[str]]
            Only these entries: ids, comma-separated or repeated, 50 at most.

        min_confidence : typing.Optional[float]
            Only entries with at least this confidence, from 0 to 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryList
            One page of entries.

        Examples
        --------
        from getatlantic import Atlantic
        from getatlantic.types import ListWikiEntriesRequestSort, ListWikiEntriesRequestDirection, ListWikiEntriesRequestScope, ListWikiEntriesRequestKind, ListWikiEntriesRequestSource, ListWikiEntriesRequestStatus

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.list_wiki_entries(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            page=1,
            limit=25,
            sort="recently_applied",
            direction="asc",
            search="search",
            repository="repository",
            scope="repository",
            kind="context_fact",
            source="github",
            status="active",
            run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            ids=[
                "9e87fed6-5634-4f62-b06c-f71f2c14463f"
            ],
            min_confidence=0.41,
        )
        """

        Validator(str).validate(organization_id, "organization_id")
        Validator(float).is_optional().validate(page, "page")
        Validator(float).is_optional().validate(limit, "limit")
        Validator(ListWikiEntriesRequestSort).is_optional().validate(sort, "sort")
        Validator(ListWikiEntriesRequestDirection).is_optional().validate(
            direction, "direction"
        )
        Validator(str).is_optional().validate(search, "search")
        Validator(str).is_optional().validate(repository, "repository")
        Validator(ListWikiEntriesRequestScope).is_optional().validate(scope, "scope")
        Validator(ListWikiEntriesRequestKind).is_optional().validate(kind, "kind")
        Validator(ListWikiEntriesRequestSource).is_optional().validate(source, "source")
        Validator(ListWikiEntriesRequestStatus).is_optional().validate(status, "status")
        Validator(str).is_optional().validate(run_id, "run_id")
        Validator(str).is_array().is_optional().validate(ids, "ids")
        Validator(float).is_optional().validate(min_confidence, "min_confidence")

        resolved_config = self._get_resolved_config(
            self._list_wiki_entries_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_query("page", page)
            .add_query("limit", limit)
            .add_query("sort", sort)
            .add_query("direction", direction)
            .add_query("organizationId", organization_id)
            .add_query("search", search)
            .add_query("repository", repository)
            .add_query("scope", scope)
            .add_query("kind", kind)
            .add_query("source", source)
            .add_query("status", status)
            .add_query("runId", run_id)
            .add_query("ids", ids)
            .add_query("minConfidence", min_confidence)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, _response_status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WikiEntryList,
            (
                None
                if response in (b"", "")
                else (
                    WikiEntryList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WikiEntryList, response)
                )
            ),
        )

    @cast_models
    def get_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        receipt_page: Optional[float] = SENTINEL,
        receipt_limit: Optional[float] = SENTINEL,
        application_page: Optional[float] = SENTINEL,
        application_limit: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> WikiEntryDetail:
        """
        The entry with its versions, the evidence behind it and the runs that used it. Evidence and runs are paged separately.

        Parameters
        ----------
        id : str
            The wiki entry id.

        organization_id : str
            The organization the entry belongs to.

        receipt_page : typing.Optional[float]
            Which page of the entry's evidence to return.

        receipt_limit : typing.Optional[float]
            How many pieces of evidence per page.

        application_page : typing.Optional[float]
            Which page of the runs that used the entry to return.

        application_limit : typing.Optional[float]
            How many runs per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDetail
            The entry.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.get_wiki_entry(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            receipt_page=1,
            receipt_limit=25,
            application_page=1,
            application_limit=25,
        )
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(organization_id, "organization_id")
        Validator(float).is_optional().validate(receipt_page, "receipt_page")
        Validator(float).is_optional().validate(receipt_limit, "receipt_limit")
        Validator(float).is_optional().validate(application_page, "application_page")
        Validator(float).is_optional().validate(application_limit, "application_limit")

        resolved_config = self._get_resolved_config(
            self._get_wiki_entry_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki/{{id}}",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_query("organizationId", organization_id)
            .add_query("receiptPage", receipt_page)
            .add_query("receiptLimit", receipt_limit)
            .add_query("applicationPage", application_page)
            .add_query("applicationLimit", application_limit)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WikiEntryDetail,
            (
                None
                if response in (b"", "")
                else (
                    WikiEntryDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WikiEntryDetail, response)
                )
            ),
        )

    @cast_models
    def delete_wiki_entry(
        self,
        id: str,
        *,
        confirmation: DeleteFactoryWikiDtoConfirmation = "DELETE",
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> WikiEntryDeleted:
        """
        Deletes the entry for good. This cannot be undone: to only stop it being used, deactivate it. The body must be `{"confirmation": "DELETE"}`.

        Parameters
        ----------
        id : str
            The wiki entry id.

        confirmation : DeleteFactoryWikiDtoConfirmation
            Must be `DELETE`, to confirm the deletion.

        organization_id : str
            The organization the entry belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDeleted
            The entry was deleted.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.delete_wiki_entry(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            confirmation="DELETE",
        )
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._delete_wiki_entry_config, request_options
        )

        request_body = DeleteFactoryWikiDto(confirmation=confirmation)
        Validator(DeleteFactoryWikiDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki/{{id}}",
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
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WikiEntryDeleted,
            (
                None
                if response in (b"", "")
                else (
                    WikiEntryDeleted.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WikiEntryDeleted, response)
                )
            ),
        )

    @cast_models
    def correct_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        canonical_text: str,
        rationale: str,
        request_options: Optional[RequestOptions] = None,
    ) -> WikiEntryDetail:
        """
        Replaces an active entry’s text with yours. The entry is superseded by a new version carrying your text and rationale, which new work uses from then on.

        Parameters
        ----------
        id : str
            The wiki entry id.

        organization_id : str
            The organization the entry belongs to.

        canonical_text : str
            The entry's corrected text, as the agent should read it.

        rationale : str
            Why the correction is right. Kept with the new version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDetail
            The new version of the entry.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.correct_wiki_entry(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
            canonical_text="canonicalText",
            rationale="rationale",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._correct_wiki_entry_config, request_options
        )

        request_body = CorrectFactoryWikiDto(
            organization_id=organization_id,
            canonical_text=canonical_text,
            rationale=rationale,
        )
        Validator(CorrectFactoryWikiDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki/{{id}}/correct",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WikiEntryDetail,
            (
                None
                if response in (b"", "")
                else (
                    WikiEntryDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WikiEntryDetail, response)
                )
            ),
        )

    @cast_models
    def deactivate_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> WikiEntryDetail:
        """
        New work stops using the entry. It stays in the wiki, marked `deactivated`, with its history and evidence.

        Parameters
        ----------
        id : str
            The wiki entry id.

        organization_id : str
            The organization the entry belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDetail
            The deactivated entry.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.deactivate_wiki_entry(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._deactivate_wiki_entry_config, request_options
        )

        request_body = DeactivateFactoryWikiDto(organization_id=organization_id)
        Validator(DeactivateFactoryWikiDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki/{{id}}/deactivate",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WikiEntryDetail,
            (
                None
                if response in (b"", "")
                else (
                    WikiEntryDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WikiEntryDetail, response)
                )
            ),
        )

    @cast_models
    def apply_wiki_entry_to_every_repository(
        self,
        id: str,
        *,
        organization_id: str,
        rationale: str,
        request_options: Optional[RequestOptions] = None,
    ) -> WikiEntryDetail:
        """
        Promotes an active repository entry to organization scope, so work in every repository uses it. If the organization already has the same entry, the evidence is added to that one. An entry that is already organization-wide is returned as it is.

        Parameters
        ----------
        id : str
            The wiki entry id.

        organization_id : str
            The organization the entry belongs to.

        rationale : str
            Why the entry holds for every repository.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDetail
            The organization-wide entry.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.apply_wiki_entry_to_every_repository(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
            rationale="rationale",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._apply_wiki_entry_to_every_repository_config, request_options
        )

        request_body = PromoteFactoryWikiDto(
            organization_id=organization_id, rationale=rationale
        )
        Validator(PromoteFactoryWikiDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki/{{id}}/promote",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WikiEntryDetail,
            (
                None
                if response in (b"", "")
                else (
                    WikiEntryDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WikiEntryDetail, response)
                )
            ),
        )

    @cast_models
    def list_repository_wikis(
        self,
        *,
        organization_id: str,
        include_hidden: Optional[bool] = SENTINEL,
        refresh: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RepositoryWikiList:
        """
        Every repository the organization’s GitHub access grants, with the state of its repository wiki: whether one was generated, is being generated, or failed.

        Parameters
        ----------
        organization_id : str
            The organization whose repositories to list.

        include_hidden : typing.Optional[bool]
            Also list the repositories the organization hid.

        refresh : typing.Optional[bool]
            Read the repository list from GitHub again instead of the cached one. Only an owner or admin can force this; for anyone else it is ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RepositoryWikiList
            The repositories and their wikis.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.list_repository_wikis(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            include_hidden=False,
            refresh=False,
        )
        """

        Validator(str).validate(organization_id, "organization_id")
        Validator(bool).is_optional().validate(include_hidden, "include_hidden")
        Validator(bool).is_optional().validate(refresh, "refresh")

        resolved_config = self._get_resolved_config(
            self._list_repository_wikis_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki/repositories",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_query("organizationId", organization_id)
            .add_query("includeHidden", include_hidden)
            .add_query("refresh", refresh)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RepositoryWikiList,
            (
                None
                if response in (b"", "")
                else (
                    RepositoryWikiList.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RepositoryWikiList, response)
                )
            ),
        )

    @cast_models
    def get_repository_wiki(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> RepositoryWiki:
        """
        The repository wiki with its published pages, each citing the source lines it is based on, and its latest generation.

        Parameters
        ----------
        id : str
            The repository wiki id, from `GET /wiki/repositories` or a generation.

        organization_id : str
            The organization the repository belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RepositoryWiki
            The repository wiki.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.get_repository_wiki(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._get_repository_wiki_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki/repositories/{{id}}",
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
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RepositoryWiki,
            (
                None
                if response in (b"", "")
                else (
                    RepositoryWiki.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RepositoryWiki, response)
                )
            ),
        )

    @cast_models
    def generate_repository_wiki(
        self,
        *,
        organization_id: str,
        repository: str,
        request_options: Optional[RequestOptions] = None,
    ) -> RepositoryWikiGeneration:
        """
        Starts writing the repository’s wiki, or writing it again from the latest commit. It runs in the background: follow `job.progress` with `GET /wiki/repositories/{id}`. If a generation is already under way, that one is returned instead of starting another. The repository must be one the organization’s GitHub access grants.

        Parameters
        ----------
        organization_id : str
            The organization the repository belongs to.

        repository : str
            The repository, as `owner/repo`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RepositoryWikiGeneration
            The generation, queued or already under way.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.wiki.generate_repository_wiki(
            organization_id="26760b72-ab32-40ef-bbb2-65de3b5a8a5d",
            repository="AUPeQNgm4/_B.JvQM1",
        )
        """

        resolved_config = self._get_resolved_config(
            self._generate_repository_wiki_config, request_options
        )

        request_body = GenerateFactoryDeepWikiDto(
            organization_id=organization_id, repository=repository
        )
        Validator(GenerateFactoryDeepWikiDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/wiki/repositories/generate",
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
            RepositoryWikiGeneration,
            (
                None
                if response in (b"", "")
                else (
                    RepositoryWikiGeneration.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RepositoryWikiGeneration, response)
                )
            ),
        )


class RawWikiClient:
    """
    Raw-response client for WikiClient.

    Each method delegates to the matching :class:`WikiClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: WikiClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_wiki_entries(
        self,
        *,
        organization_id: str,
        page: Optional[float] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        sort: Optional[ListWikiEntriesRequestSort] = SENTINEL,
        direction: Optional[ListWikiEntriesRequestDirection] = SENTINEL,
        search: Optional[str] = SENTINEL,
        repository: Optional[str] = SENTINEL,
        scope: Optional[ListWikiEntriesRequestScope] = SENTINEL,
        kind: Optional[ListWikiEntriesRequestKind] = SENTINEL,
        source: Optional[ListWikiEntriesRequestSource] = SENTINEL,
        status: Optional[ListWikiEntriesRequestStatus] = SENTINEL,
        run_id: Optional[str] = SENTINEL,
        ids: Optional[List[str]] = SENTINEL,
        min_confidence: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryList]:
        data = WikiClient.list_wiki_entries(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page": page,
                        "limit": limit,
                        "sort": sort,
                        "direction": direction,
                        "search": search,
                        "repository": repository,
                        "scope": scope,
                        "kind": kind,
                        "source": source,
                        "status": status,
                        "run_id": run_id,
                        "ids": ids,
                        "min_confidence": min_confidence,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        receipt_page: Optional[float] = SENTINEL,
        receipt_limit: Optional[float] = SENTINEL,
        application_page: Optional[float] = SENTINEL,
        application_limit: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDetail]:
        data = WikiClient.get_wiki_entry(
            self._client,
            id,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "receipt_page": receipt_page,
                        "receipt_limit": receipt_limit,
                        "application_page": application_page,
                        "application_limit": application_limit,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete_wiki_entry(
        self,
        id: str,
        *,
        confirmation: DeleteFactoryWikiDtoConfirmation = "DELETE",
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDeleted]:
        data = WikiClient.delete_wiki_entry(
            self._client,
            id,
            confirmation=confirmation,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def correct_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        canonical_text: str,
        rationale: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDetail]:
        data = WikiClient.correct_wiki_entry(
            self._client,
            id,
            organization_id=organization_id,
            canonical_text=canonical_text,
            rationale=rationale,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def deactivate_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDetail]:
        data = WikiClient.deactivate_wiki_entry(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def apply_wiki_entry_to_every_repository(
        self,
        id: str,
        *,
        organization_id: str,
        rationale: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDetail]:
        data = WikiClient.apply_wiki_entry_to_every_repository(
            self._client,
            id,
            organization_id=organization_id,
            rationale=rationale,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_repository_wikis(
        self,
        *,
        organization_id: str,
        include_hidden: Optional[bool] = SENTINEL,
        refresh: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RepositoryWikiList]:
        data = WikiClient.list_repository_wikis(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_hidden": include_hidden,
                        "refresh": refresh,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_repository_wiki(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RepositoryWiki]:
        data = WikiClient.get_repository_wiki(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def generate_repository_wiki(
        self,
        *,
        organization_id: str,
        repository: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RepositoryWikiGeneration]:
        data = WikiClient.generate_repository_wiki(
            self._client,
            organization_id=organization_id,
            repository=repository,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncWikiClient(WikiClient):
    """
    Async wrapper for WikiClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawWikiClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawWikiClient(self)

    def list_wiki_entries(
        self,
        *,
        organization_id: str,
        page: Optional[float] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        sort: Optional[ListWikiEntriesRequestSort] = SENTINEL,
        direction: Optional[ListWikiEntriesRequestDirection] = SENTINEL,
        search: Optional[str] = SENTINEL,
        repository: Optional[str] = SENTINEL,
        scope: Optional[ListWikiEntriesRequestScope] = SENTINEL,
        kind: Optional[ListWikiEntriesRequestKind] = SENTINEL,
        source: Optional[ListWikiEntriesRequestSource] = SENTINEL,
        status: Optional[ListWikiEntriesRequestStatus] = SENTINEL,
        run_id: Optional[str] = SENTINEL,
        ids: Optional[List[str]] = SENTINEL,
        min_confidence: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WikiEntryList]:  # type: ignore[override]
        """
        The entries Atlantic has learned about the organization’s repositories, from its GitHub and Linear activity and from its own runs, plus the ones people wrote. Filter, sort and page through them; by default the most recently used come first.

        Parameters
        ----------
        organization_id : str
            The organization whose wiki to list.

        page : typing.Optional[float]
            Which page to return.

        limit : typing.Optional[float]
            Entries per page.

        sort : typing.Optional[ListWikiEntriesRequestSort]
            What to order the entries by.

        direction : typing.Optional[ListWikiEntriesRequestDirection]
            Sort order.

        search : typing.Optional[str]
            Words to look for in the entries' text.

        repository : typing.Optional[str]
            Only entries for this repository, as `owner/repo`.

        scope : typing.Optional[ListWikiEntriesRequestScope]
            Only repository-scoped or only organization-wide entries.

        kind : typing.Optional[ListWikiEntriesRequestKind]
            Only facts or only lessons.

        source : typing.Optional[ListWikiEntriesRequestSource]
            Only entries that first came from this source.

        status : typing.Optional[ListWikiEntriesRequestStatus]
            Only entries in this status.

        run_id : typing.Optional[str]
            Only entries this run used.

        ids : typing.Optional[typing.Sequence[str]]
            Only these entries: ids, comma-separated or repeated, 50 at most.

        min_confidence : typing.Optional[float]
            Only entries with at least this confidence, from 0 to 1.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryList
            One page of entries.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic
        from getatlantic.types import ListWikiEntriesRequestSort, ListWikiEntriesRequestDirection, ListWikiEntriesRequestScope, ListWikiEntriesRequestKind, ListWikiEntriesRequestSource, ListWikiEntriesRequestStatus

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.list_wiki_entries(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                page=1,
                limit=25,
                sort="recently_applied",
                direction="asc",
                search="search",
                repository="repository",
                scope="repository",
                kind="context_fact",
                source="github",
                status="active",
                run_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                ids=[
                    "9e87fed6-5634-4f62-b06c-f71f2c14463f"
                ],
                min_confidence=0.41,
            )


        asyncio.run(main())
        """
        return to_async(super().list_wiki_entries)(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page": page,
                        "limit": limit,
                        "sort": sort,
                        "direction": direction,
                        "search": search,
                        "repository": repository,
                        "scope": scope,
                        "kind": kind,
                        "source": source,
                        "status": status,
                        "run_id": run_id,
                        "ids": ids,
                        "min_confidence": min_confidence,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        receipt_page: Optional[float] = SENTINEL,
        receipt_limit: Optional[float] = SENTINEL,
        application_page: Optional[float] = SENTINEL,
        application_limit: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WikiEntryDetail]:  # type: ignore[override]
        """
        The entry with its versions, the evidence behind it and the runs that used it. Evidence and runs are paged separately.

        Parameters
        ----------
        id : str
            The wiki entry id.

        organization_id : str
            The organization the entry belongs to.

        receipt_page : typing.Optional[float]
            Which page of the entry's evidence to return.

        receipt_limit : typing.Optional[float]
            How many pieces of evidence per page.

        application_page : typing.Optional[float]
            Which page of the runs that used the entry to return.

        application_limit : typing.Optional[float]
            How many runs per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDetail
            The entry.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.get_wiki_entry(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                receipt_page=1,
                receipt_limit=25,
                application_page=1,
                application_limit=25,
            )


        asyncio.run(main())
        """
        return to_async(super().get_wiki_entry)(
            id,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "receipt_page": receipt_page,
                        "receipt_limit": receipt_limit,
                        "application_page": application_page,
                        "application_limit": application_limit,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def delete_wiki_entry(
        self,
        id: str,
        *,
        confirmation: DeleteFactoryWikiDtoConfirmation = "DELETE",
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WikiEntryDeleted]:  # type: ignore[override]
        """
        Deletes the entry for good. This cannot be undone: to only stop it being used, deactivate it. The body must be `{"confirmation": "DELETE"}`.

        Parameters
        ----------
        id : str
            The wiki entry id.

        confirmation : DeleteFactoryWikiDtoConfirmation
            Must be `DELETE`, to confirm the deletion.

        organization_id : str
            The organization the entry belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDeleted
            The entry was deleted.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.delete_wiki_entry(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                confirmation="DELETE",
            )


        asyncio.run(main())
        """
        return to_async(super().delete_wiki_entry)(
            id,
            confirmation=confirmation,
            organization_id=organization_id,
            request_options=request_options,
        )

    def correct_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        canonical_text: str,
        rationale: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WikiEntryDetail]:  # type: ignore[override]
        """
        Replaces an active entry’s text with yours. The entry is superseded by a new version carrying your text and rationale, which new work uses from then on.

        Parameters
        ----------
        id : str
            The wiki entry id.

        organization_id : str
            The organization the entry belongs to.

        canonical_text : str
            The entry's corrected text, as the agent should read it.

        rationale : str
            Why the correction is right. Kept with the new version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDetail
            The new version of the entry.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.correct_wiki_entry(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
                canonical_text="canonicalText",
                rationale="rationale",
            )


        asyncio.run(main())
        """
        return to_async(super().correct_wiki_entry)(
            id,
            organization_id=organization_id,
            canonical_text=canonical_text,
            rationale=rationale,
            request_options=request_options,
        )

    def deactivate_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WikiEntryDetail]:  # type: ignore[override]
        """
        New work stops using the entry. It stays in the wiki, marked `deactivated`, with its history and evidence.

        Parameters
        ----------
        id : str
            The wiki entry id.

        organization_id : str
            The organization the entry belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDetail
            The deactivated entry.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.deactivate_wiki_entry(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
            )


        asyncio.run(main())
        """
        return to_async(super().deactivate_wiki_entry)(
            id, organization_id=organization_id, request_options=request_options
        )

    def apply_wiki_entry_to_every_repository(
        self,
        id: str,
        *,
        organization_id: str,
        rationale: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WikiEntryDetail]:  # type: ignore[override]
        """
        Promotes an active repository entry to organization scope, so work in every repository uses it. If the organization already has the same entry, the evidence is added to that one. An entry that is already organization-wide is returned as it is.

        Parameters
        ----------
        id : str
            The wiki entry id.

        organization_id : str
            The organization the entry belongs to.

        rationale : str
            Why the entry holds for every repository.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WikiEntryDetail
            The organization-wide entry.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.apply_wiki_entry_to_every_repository(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="094c5bfc-cf8b-4142-9e38-62c7123ed71b",
                rationale="rationale",
            )


        asyncio.run(main())
        """
        return to_async(super().apply_wiki_entry_to_every_repository)(
            id,
            organization_id=organization_id,
            rationale=rationale,
            request_options=request_options,
        )

    def list_repository_wikis(
        self,
        *,
        organization_id: str,
        include_hidden: Optional[bool] = SENTINEL,
        refresh: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RepositoryWikiList]:  # type: ignore[override]
        """
        Every repository the organization’s GitHub access grants, with the state of its repository wiki: whether one was generated, is being generated, or failed.

        Parameters
        ----------
        organization_id : str
            The organization whose repositories to list.

        include_hidden : typing.Optional[bool]
            Also list the repositories the organization hid.

        refresh : typing.Optional[bool]
            Read the repository list from GitHub again instead of the cached one. Only an owner or admin can force this; for anyone else it is ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RepositoryWikiList
            The repositories and their wikis.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.list_repository_wikis(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                include_hidden=False,
                refresh=False,
            )


        asyncio.run(main())
        """
        return to_async(super().list_repository_wikis)(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_hidden": include_hidden,
                        "refresh": refresh,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_repository_wiki(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RepositoryWiki]:  # type: ignore[override]
        """
        The repository wiki with its published pages, each citing the source lines it is based on, and its latest generation.

        Parameters
        ----------
        id : str
            The repository wiki id, from `GET /wiki/repositories` or a generation.

        organization_id : str
            The organization the repository belongs to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RepositoryWiki
            The repository wiki.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.get_repository_wiki(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_repository_wiki)(
            id, organization_id=organization_id, request_options=request_options
        )

    def generate_repository_wiki(
        self,
        *,
        organization_id: str,
        repository: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RepositoryWikiGeneration]:  # type: ignore[override]
        """
        Starts writing the repository’s wiki, or writing it again from the latest commit. It runs in the background: follow `job.progress` with `GET /wiki/repositories/{id}`. If a generation is already under way, that one is returned instead of starting another. The repository must be one the organization’s GitHub access grants.

        Parameters
        ----------
        organization_id : str
            The organization the repository belongs to.

        repository : str
            The repository, as `owner/repo`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RepositoryWikiGeneration
            The generation, queued or already under way.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.wiki.generate_repository_wiki(
                organization_id="26760b72-ab32-40ef-bbb2-65de3b5a8a5d",
                repository="AUPeQNgm4/_B.JvQM1",
            )


        asyncio.run(main())
        """
        return to_async(super().generate_repository_wiki)(
            organization_id=organization_id,
            repository=repository,
            request_options=request_options,
        )


class AsyncRawWikiClient:
    """
    Async raw-response client for AsyncWikiClient.
    """

    def __init__(self, client: AsyncWikiClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_wiki_entries(
        self,
        *,
        organization_id: str,
        page: Optional[float] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        sort: Optional[ListWikiEntriesRequestSort] = SENTINEL,
        direction: Optional[ListWikiEntriesRequestDirection] = SENTINEL,
        search: Optional[str] = SENTINEL,
        repository: Optional[str] = SENTINEL,
        scope: Optional[ListWikiEntriesRequestScope] = SENTINEL,
        kind: Optional[ListWikiEntriesRequestKind] = SENTINEL,
        source: Optional[ListWikiEntriesRequestSource] = SENTINEL,
        status: Optional[ListWikiEntriesRequestStatus] = SENTINEL,
        run_id: Optional[str] = SENTINEL,
        ids: Optional[List[str]] = SENTINEL,
        min_confidence: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryList]:
        data = await AsyncWikiClient.list_wiki_entries(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page": page,
                        "limit": limit,
                        "sort": sort,
                        "direction": direction,
                        "search": search,
                        "repository": repository,
                        "scope": scope,
                        "kind": kind,
                        "source": source,
                        "status": status,
                        "run_id": run_id,
                        "ids": ids,
                        "min_confidence": min_confidence,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        receipt_page: Optional[float] = SENTINEL,
        receipt_limit: Optional[float] = SENTINEL,
        application_page: Optional[float] = SENTINEL,
        application_limit: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDetail]:
        data = await AsyncWikiClient.get_wiki_entry(
            self._client,
            id,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "receipt_page": receipt_page,
                        "receipt_limit": receipt_limit,
                        "application_page": application_page,
                        "application_limit": application_limit,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete_wiki_entry(
        self,
        id: str,
        *,
        confirmation: DeleteFactoryWikiDtoConfirmation = "DELETE",
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDeleted]:
        data = await AsyncWikiClient.delete_wiki_entry(
            self._client,
            id,
            confirmation=confirmation,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def correct_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        canonical_text: str,
        rationale: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDetail]:
        data = await AsyncWikiClient.correct_wiki_entry(
            self._client,
            id,
            organization_id=organization_id,
            canonical_text=canonical_text,
            rationale=rationale,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def deactivate_wiki_entry(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDetail]:
        data = await AsyncWikiClient.deactivate_wiki_entry(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def apply_wiki_entry_to_every_repository(
        self,
        id: str,
        *,
        organization_id: str,
        rationale: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WikiEntryDetail]:
        data = await AsyncWikiClient.apply_wiki_entry_to_every_repository(
            self._client,
            id,
            organization_id=organization_id,
            rationale=rationale,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_repository_wikis(
        self,
        *,
        organization_id: str,
        include_hidden: Optional[bool] = SENTINEL,
        refresh: Optional[bool] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RepositoryWikiList]:
        data = await AsyncWikiClient.list_repository_wikis(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "include_hidden": include_hidden,
                        "refresh": refresh,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_repository_wiki(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RepositoryWiki]:
        data = await AsyncWikiClient.get_repository_wiki(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def generate_repository_wiki(
        self,
        *,
        organization_id: str,
        repository: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RepositoryWikiGeneration]:
        data = await AsyncWikiClient.generate_repository_wiki(
            self._client,
            organization_id=organization_id,
            repository=repository,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
