from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import (
    Error,
    FactoryWorkGrantDto,
    PreviewAccess,
    PreviewShare,
    PreviewShareRevoked,
    QaLoginReceipt,
    ReplaceFactoryWorkGrantsDto,
    RequestFixesDto,
    RerunRunDto,
    RerunRunDtoCapability,
    Run,
    RunCounts,
    RunDetail,
    RunFileDiff,
    RunListItem,
    RunQaCoverage,
    RunRecordings,
    RunTimelineEvent,
    StartRunDto,
    StartRunDtoCapability,
    StartRunTaskDto,
    SubmitQaLoginDto,
    UpdateFactoryWorkAccessDto,
    UpdateFactoryWorkAccessDtoOrgAccess,
    UpdateFactoryWorkAccessDtoVisibility,
    WorkAccess,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import AtlanticEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class RunsClient(BaseService):
    """
    Fern-style resource client for RunsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_runs_config: SdkConfig = {}
        self._start_run_config: SdkConfig = {}
        self._get_run_config: SdkConfig = {}
        self._get_who_sees_run_config: SdkConfig = {}
        self._change_who_sees_run_config: SdkConfig = {}
        self._share_run_config: SdkConfig = {}
        self._cancel_run_config: SdkConfig = {}
        self._get_runs_code_changes_config: SdkConfig = {}
        self._get_sign_in_link_to_runs_preview_config: SdkConfig = {}
        self._list_runs_preview_share_links_config: SdkConfig = {}
        self._share_runs_preview_config: SdkConfig = {}
        self._revoke_preview_share_link_config: SdkConfig = {}
        self._get_runs_test_coverage_config: SdkConfig = {}
        self._give_run_login_for_its_tests_config: SdkConfig = {}
        self._list_runs_test_recordings_config: SdkConfig = {}
        self._request_fixes_on_runs_pull_request_config: SdkConfig = {}
        self._run_finished_run_again_config: SdkConfig = {}
        self._get_runs_timeline_config: SdkConfig = {}
        self._count_runs_config: SdkConfig = {}

    def set_list_runs_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_runs.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_runs_config = config
        return self

    def set_start_run_config(self, config: SdkConfig):
        """
        Sets method-level configuration for start_run.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._start_run_config = config
        return self

    def set_get_run_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_run.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_run_config = config
        return self

    def set_get_who_sees_run_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_who_sees_run.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_who_sees_run_config = config
        return self

    def set_change_who_sees_run_config(self, config: SdkConfig):
        """
        Sets method-level configuration for change_who_sees_run.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._change_who_sees_run_config = config
        return self

    def set_share_run_config(self, config: SdkConfig):
        """
        Sets method-level configuration for share_run.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._share_run_config = config
        return self

    def set_cancel_run_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel_run.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_run_config = config
        return self

    def set_get_runs_code_changes_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_runs_code_changes.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_runs_code_changes_config = config
        return self

    def set_get_sign_in_link_to_runs_preview_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_sign_in_link_to_runs_preview.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_sign_in_link_to_runs_preview_config = config
        return self

    def set_list_runs_preview_share_links_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_runs_preview_share_links.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_runs_preview_share_links_config = config
        return self

    def set_share_runs_preview_config(self, config: SdkConfig):
        """
        Sets method-level configuration for share_runs_preview.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._share_runs_preview_config = config
        return self

    def set_revoke_preview_share_link_config(self, config: SdkConfig):
        """
        Sets method-level configuration for revoke_preview_share_link.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._revoke_preview_share_link_config = config
        return self

    def set_get_runs_test_coverage_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_runs_test_coverage.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_runs_test_coverage_config = config
        return self

    def set_give_run_login_for_its_tests_config(self, config: SdkConfig):
        """
        Sets method-level configuration for give_run_login_for_its_tests.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._give_run_login_for_its_tests_config = config
        return self

    def set_list_runs_test_recordings_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_runs_test_recordings.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_runs_test_recordings_config = config
        return self

    def set_request_fixes_on_runs_pull_request_config(self, config: SdkConfig):
        """
        Sets method-level configuration for request_fixes_on_runs_pull_request.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._request_fixes_on_runs_pull_request_config = config
        return self

    def set_run_finished_run_again_config(self, config: SdkConfig):
        """
        Sets method-level configuration for run_finished_run_again.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._run_finished_run_again_config = config
        return self

    def set_get_runs_timeline_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_runs_timeline.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_runs_timeline_config = config
        return self

    def set_count_runs_config(self, config: SdkConfig):
        """
        Sets method-level configuration for count_runs.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._count_runs_config = config
        return self

    @property
    def with_raw_response(self) -> "RawRunsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawRunsClient(self)

    @cast_models
    def list_runs(
        self,
        *,
        organization_id: str,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        outcome: Optional[str] = SENTINEL,
        except_outcome: Optional[str] = SENTINEL,
        repository: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> List[RunListItem]:
        """
        The organization's runs, newest first, a page at a time. For the next page, pass the `id` of the last run you have as `cursor`; a page shorter than `limit` is the last one.

        Parameters
        ----------
        organization_id : str
            The organization whose runs to read.

        cursor : typing.Optional[str]
            The `id` of the last run of the previous page.

        limit : typing.Optional[float]
            Runs per page, from 1 to 100. Defaults to 50.

        outcome : typing.Optional[str]
            Only runs with one of these outcomes, comma-separated (at most 20). A run's outcome is its pull requests' `merged` or `closed` once they have ended, and its status until then.

        except_outcome : typing.Optional[str]
            Only runs with none of these outcomes, comma-separated (at most 20).

        repository : typing.Optional[str]
            Exact owner/repo from PRs, routing or a single target.

        search : typing.Optional[str]
            Literal text in a run title or summary.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunListItem]
            One page of runs.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.list_runs(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            cursor="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            limit=8.08,
            outcome="merged,closed",
            except_outcome="cancelled,nothing_to_do",
            repository="repository",
            search="search",
        )
        """

        Validator(str).validate(organization_id, "organization_id")
        Validator(str).is_optional().validate(cursor, "cursor")
        Validator(float).is_optional().validate(limit, "limit")
        Validator(str).is_optional().validate(outcome, "outcome")
        Validator(str).is_optional().validate(except_outcome, "except_outcome")
        Validator(str).is_optional().validate(repository, "repository")
        Validator(str).is_optional().validate(search, "search")

        resolved_config = self._get_resolved_config(
            self._list_runs_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_query("organizationId", organization_id)
            .add_query("cursor", cursor)
            .add_query("limit", limit)
            .add_query("outcome", outcome)
            .add_query("exceptOutcome", except_outcome)
            .add_query("repository", repository)
            .add_query("search", search)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[RunListItem],
            (
                [
                    RunListItem.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[RunListItem], (response if isinstance(response, list) else [])
                )
            ),
        )

    @cast_models
    def start_run(
        self,
        *,
        organization_id: str,
        stream_id: str,
        target_repos: Optional[List[str]] = SENTINEL,
        target_repo: Optional[str] = SENTINEL,
        capability: Optional[StartRunDtoCapability] = SENTINEL,
        task: Optional[StartRunTaskDto] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Run:
        """
        Queues a run on the organization's repositories and answers at once. With a `task`, the run works on that task; without one, it looks through the organization's connected sources for a problem worth fixing. Follow it with `GET /runs/{id}` or `GET /runs/{id}/timeline`.

        A task start is safe to retry: the same `streamId` returns the run the first request started instead of starting another.

        Parameters
        ----------
        organization_id : str
            The organization the run belongs to.

        stream_id : str
            A UUID v4 you generate for this start. A start with a `task` is safe to retry with the same `streamId`: it returns the run the first request started.

        target_repos : typing.Optional[typing.Sequence[str]]
            Repositories (`owner/repo`) the run may change. It opens one pull request in each repository it actually changes. Defaults to the repositories selected in the organization's settings.

        target_repo : typing.Optional[str]
            Deprecated: use `targetRepos`. Ignored when `targetRepos` is present.

        capability : typing.Optional[StartRunDtoCapability]
            How much effort the run spends on each step: `low`, `medium`, `high` or `max`, or `auto` to size it from the problem. Defaults to the organization's setting (`medium` when none is set).

        task : typing.Optional[StartRunTaskDto]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run, queued.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.start_run(
            organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
            stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
            task={
                "ref": "ENG-123",
                "title": "Apply the discount code to the checkout total",
                "detail": "detail"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._start_run_config, request_options
        )

        request_body = StartRunDto(
            organization_id=organization_id,
            stream_id=stream_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "target_repo": target_repo,
                        "capability": capability,
                        "task": task,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(StartRunDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs",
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
            Run,
            (
                None
                if response in (b"", "")
                else (
                    Run.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Run, response)
                )
            ),
        )

    @cast_models
    def get_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> RunDetail:
        """
        The run as it stands now, with what to do about it when it did not finish cleanly (`remedy`) and what it was charged.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunDetail
            The run.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.get_run(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._get_run_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RunDetail,
            (
                None
                if response in (b"", "")
                else (
                    RunDetail.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RunDetail, response)
                )
            ),
        )

    @cast_models
    def get_who_sees_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> WorkAccess:
        """
        The run’s visibility, what the organization may do with it, and every member and group it is shared with.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the run.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.get_who_sees_run(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._get_who_sees_run_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/access",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WorkAccess,
            (
                None
                if response in (b"", "")
                else (
                    WorkAccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WorkAccess, response)
                )
            ),
        )

    @cast_models
    def change_who_sees_run(
        self,
        id: str,
        *,
        visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = SENTINEL,
        org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> WorkAccess:
        """
        Changes the run’s `visibility` or `orgAccess`; fields left out stay as they are. Its creator may change it, and so may someone whose role lets them act on everyone’s items of this kind; once the organization locks sharing, only someone who may change its settings can. Answers `404` where the organization has sharing turned off.

        Parameters
        ----------
        id : str
            The run id.

        visibility : typing.Optional[UpdateFactoryWorkAccessDtoVisibility]
            `org`: everyone in the organization sees it. `private`: only its creator and the people and groups it is shared with. `groups`: the same, meant for sharing with groups.

        org_access : typing.Optional[UpdateFactoryWorkAccessDtoOrgAccess]
            What the organization may do while the visibility is `org`: `edit` (act on it) or `view` (only read it).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the run now.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.change_who_sees_run(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._change_who_sees_run_config, request_options
        )

        request_body = UpdateFactoryWorkAccessDto(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "visibility": visibility,
                        "org_access": org_access,
                    }.items()
                    if v is not SENTINEL
                }
            )
        )
        Validator(UpdateFactoryWorkAccessDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/access",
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
            WorkAccess,
            (
                None
                if response in (b"", "")
                else (
                    WorkAccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WorkAccess, response)
                )
            ),
        )

    @cast_models
    def share_run(
        self,
        id: str,
        *,
        grants: List[FactoryWorkGrantDto],
        request_options: Optional[RequestOptions] = None,
    ) -> WorkAccess:
        """
        Replaces every member and group the run is shared with. Each must belong to the organization. Its creator may change it, and so may someone whose role lets them act on everyone’s items of this kind; once the organization locks sharing, only someone who may change its settings can. Answers `404` where the organization has sharing turned off.

        Parameters
        ----------
        id : str
            The run id.

        grants : typing.Sequence[FactoryWorkGrantDto]
            Every member and group it is shared with; anyone left out loses access. An empty list removes every share.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the run now.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.share_run(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            grants=[
                {
                    "principal_type": "user",
                    "principal_id": "ebdf685e-db96-4a74-bee8-0961be0479ac",
                    "access": "view"
                }
            ],
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._share_run_config, request_options
        )

        request_body = ReplaceFactoryWorkGrantsDto(grants=grants)
        Validator(ReplaceFactoryWorkGrantsDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/access/grants",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            WorkAccess,
            (
                None
                if response in (b"", "")
                else (
                    WorkAccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(WorkAccess, response)
                )
            ),
        )

    @cast_models
    def cancel_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Run:
        """
        Stops a queued or running run.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The cancelled run.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.cancel_run(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._cancel_run_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/cancel",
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
        )

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            Run,
            (
                None
                if response in (b"", "")
                else (
                    Run.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Run, response)
                )
            ),
        )

    @cast_models
    def get_runs_code_changes(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> List[RunFileDiff]:
        """
        The changes in each of the run's pull requests, file by file, as GitHub has them now. Empty until the run opens a pull request.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunFileDiff]
            The changed files.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.get_runs_code_changes(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._get_runs_code_changes_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/code-diffs",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[RunFileDiff],
            (
                [
                    RunFileDiff.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[RunFileDiff], (response if isinstance(response, list) else [])
                )
            ),
        )

    @cast_models
    def get_sign_in_link_to_runs_preview(
        self,
        id: str,
        *,
        return_: Optional[Any] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PreviewAccess:
        """
        A link that signs a browser in to the run's preview as you. Open it within a minute.

        Parameters
        ----------
        id : str
            The run id.

        return_ : typing.Optional[typing.Any]
            The path in the preview to land on, starting with `/`. Defaults to `/`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewAccess
            The sign-in link.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.get_sign_in_link_to_runs_preview(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            return_="",
        )
        """

        Validator(str).validate(id, "id")
        Validator(Any).is_optional().validate(return_, "return_")

        resolved_config = self._get_resolved_config(
            self._get_sign_in_link_to_runs_preview_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/preview-access",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_query("return", return_)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PreviewAccess,
            (
                None
                if response in (b"", "")
                else (
                    PreviewAccess.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PreviewAccess, response)
                )
            ),
        )

    @cast_models
    def list_runs_preview_share_links(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> List[PreviewShare]:
        """
        The links that still open the preview, newest first.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PreviewShare]
            The open links.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.list_runs_preview_share_links(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._list_runs_preview_share_links_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/preview-shares",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[PreviewShare],
            (
                [
                    PreviewShare.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[PreviewShare], (response if isinstance(response, list) else [])
                )
            ),
        )

    @cast_models
    def share_runs_preview(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> PreviewShare:
        """
        Makes a link that opens the run's preview for someone outside the organization, without an account. By default a link works for a week and a preview has at most 20 open links; answers `400` at that limit.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewShare
            The share link.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.share_runs_preview(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._share_runs_preview_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/preview-shares",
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
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PreviewShare,
            (
                None
                if response in (b"", "")
                else (
                    PreviewShare.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PreviewShare, response)
                )
            ),
        )

    @cast_models
    def revoke_preview_share_link(
        self,
        id: str,
        share_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> PreviewShareRevoked:
        """
        The link, and every browser it already signed in, stops opening the preview.

        Parameters
        ----------
        id : str
            The run id.

        share_id : str
            The share link id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewShareRevoked
            The link is revoked.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.revoke_preview_share_link(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            share_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(share_id, "share_id")

        resolved_config = self._get_resolved_config(
            self._revoke_preview_share_link_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/preview-shares/{{shareId}}",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_path("shareId", share_id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            PreviewShareRevoked,
            (
                None
                if response in (b"", "")
                else (
                    PreviewShareRevoked.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PreviewShareRevoked, response)
                )
            ),
        )

    @cast_models
    def get_runs_test_coverage(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> RunQaCoverage:
        """
        Every test scenario the run planned, by repository, with its result on the last commits the run pushed, and whether all the required ones passed.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunQaCoverage
            The coverage.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.get_runs_test_coverage(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._get_runs_test_coverage_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/qa-coverage",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RunQaCoverage,
            (
                None
                if response in (b"", "")
                else (
                    RunQaCoverage.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RunQaCoverage, response)
                )
            ),
        )

    @cast_models
    def give_run_login_for_its_tests(
        self,
        id: str,
        *,
        email: str,
        password: str,
        request_options: Optional[RequestOptions] = None,
    ) -> QaLoginReceipt:
        """
        Stores, encrypted, the account the run's browser test signs in with, for the run's first repository; later runs on that repository use it too. A run waiting for a login picks it up, and one that stopped for want of a login continues (`resumed: true`).

        Parameters
        ----------
        id : str
            The run id.

        email : str
            The account the QA agent signs in as (email or username).

        password : str
            The password for that account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QaLoginReceipt
            The login is stored.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.give_run_login_for_its_tests(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            email="email",
            password="password",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._give_run_login_for_its_tests_config, request_options
        )

        request_body = SubmitQaLoginDto(email=email, password=password)
        Validator(SubmitQaLoginDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/qa-login",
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

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            QaLoginReceipt,
            (
                None
                if response in (b"", "")
                else (
                    QaLoginReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(QaLoginReceipt, response)
                )
            ),
        )

    @cast_models
    def list_runs_test_recordings(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> RunRecordings:
        """
        Videos of the run's browser and mobile test sessions, from its latest round of tests.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunRecordings
            The recordings.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.list_runs_test_recordings(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._list_runs_test_recordings_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/qa/recordings",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RunRecordings,
            (
                None
                if response in (b"", "")
                else (
                    RunRecordings.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RunRecordings, response)
                )
            ),
        )

    @cast_models
    def request_fixes_on_runs_pull_request(
        self,
        id: str,
        *,
        guidance: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Run:
        """
        Sends a finished run back to work on the pull request it opened: it changes the branch, boots the preview and tests it again. Leave `guidance` empty to have it address the findings already on the pull request.

        Parameters
        ----------
        id : str
            The run id.

        guidance : typing.Optional[str]
            What to change, in the requester’s own words. Empty means the findings already disclosed on the pull request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run, queued again.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.request_fixes_on_runs_pull_request(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._request_fixes_on_runs_pull_request_config, request_options
        )

        request_body = RequestFixesDto(
            **dict[str, Any](
                {k: v for k, v in {"guidance": guidance}.items() if v is not SENTINEL}
            )
        )
        Validator(RequestFixesDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/request-fixes",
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

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            Run,
            (
                None
                if response in (b"", "")
                else (
                    Run.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Run, response)
                )
            ),
        )

    @cast_models
    def run_finished_run_again(
        self,
        id: str,
        *,
        stream_id: str,
        capability: Optional[RerunRunDtoCapability] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Run:
        """
        Starts a new run for the same record and repositories as a finished one. The new run starts from the beginning and is told how the earlier one went; `rerunOf` on the new run names the earlier one.

        Parameters
        ----------
        id : str
            The run id.

        stream_id : str
            A UUID v4 you generate for the new run.

        capability : typing.Optional[RerunRunDtoCapability]
            Capability tier for the new run, or `auto`. Defaults to the organization's setting, not the tier of the run being repeated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The new run, queued.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.run_finished_run_again(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            stream_id="81bc5e22-8233-43d8-9e99-a02a4b036b03",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._run_finished_run_again_config, request_options
        )

        request_body = RerunRunDto(
            stream_id=stream_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"capability": capability}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(RerunRunDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/rerun",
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

        response, status, content = self.send_request(serialized_request)
        return _typing_cast(
            Run,
            (
                None
                if response in (b"", "")
                else (
                    Run.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Run, response)
                )
            ),
        )

    @cast_models
    def get_runs_timeline(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> List[RunTimelineEvent]:
        """
        Every event the run has recorded so far, in order. Poll it while the run is in progress, or read it once at the end.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunTimelineEvent]
            The events.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.get_runs_timeline(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._get_runs_timeline_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/{{id}}/timeline",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[RunTimelineEvent],
            (
                [
                    RunTimelineEvent.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[RunTimelineEvent],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def count_runs(
        self,
        *,
        organization_id: str,
        repository: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RunCounts:
        """
        How many runs the organization has, in all and under each outcome `GET /runs` filters by.

        Parameters
        ----------
        organization_id : str
            The organization whose runs to read.

        repository : typing.Optional[str]
            Exact owner/repo from PRs, routing or a single target.

        search : typing.Optional[str]
            Literal text in a run title or summary.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunCounts
            The counts.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.runs.count_runs(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            repository="repository",
            search="search",
        )
        """

        Validator(str).validate(organization_id, "organization_id")
        Validator(str).is_optional().validate(repository, "repository")
        Validator(str).is_optional().validate(search, "search")

        resolved_config = self._get_resolved_config(
            self._count_runs_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/runs/counts",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_query("organizationId", organization_id)
            .add_query("repository", repository)
            .add_query("search", search)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RunCounts,
            (
                None
                if response in (b"", "")
                else (
                    RunCounts.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RunCounts, response)
                )
            ),
        )


class RawRunsClient:
    """
    Raw-response client for RunsClient.

    Each method delegates to the matching :class:`RunsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: RunsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_runs(
        self,
        *,
        organization_id: str,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        outcome: Optional[str] = SENTINEL,
        except_outcome: Optional[str] = SENTINEL,
        repository: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[RunListItem]]:
        data = RunsClient.list_runs(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "limit": limit,
                        "outcome": outcome,
                        "except_outcome": except_outcome,
                        "repository": repository,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def start_run(
        self,
        *,
        organization_id: str,
        stream_id: str,
        target_repos: Optional[List[str]] = SENTINEL,
        target_repo: Optional[str] = SENTINEL,
        capability: Optional[StartRunDtoCapability] = SENTINEL,
        task: Optional[StartRunTaskDto] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Run]:
        data = RunsClient.start_run(
            self._client,
            organization_id=organization_id,
            stream_id=stream_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "target_repo": target_repo,
                        "capability": capability,
                        "task": task,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RunDetail]:
        data = RunsClient.get_run(self._client, id, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def get_who_sees_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[WorkAccess]:
        data = RunsClient.get_who_sees_run(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def change_who_sees_run(
        self,
        id: str,
        *,
        visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = SENTINEL,
        org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkAccess]:
        data = RunsClient.change_who_sees_run(
            self._client,
            id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "visibility": visibility,
                        "org_access": org_access,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def share_run(
        self,
        id: str,
        *,
        grants: List[FactoryWorkGrantDto],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkAccess]:
        data = RunsClient.share_run(
            self._client, id, grants=grants, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def cancel_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Run]:
        data = RunsClient.cancel_run(self._client, id, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def get_runs_code_changes(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[RunFileDiff]]:
        data = RunsClient.get_runs_code_changes(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_sign_in_link_to_runs_preview(
        self,
        id: str,
        *,
        return_: Optional[Any] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PreviewAccess]:
        data = RunsClient.get_sign_in_link_to_runs_preview(
            self._client,
            id,
            **dict[str, Any](
                {k: v for k, v in {"return_": return_}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_runs_preview_share_links(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[PreviewShare]]:
        data = RunsClient.list_runs_preview_share_links(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def share_runs_preview(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PreviewShare]:
        data = RunsClient.share_runs_preview(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def revoke_preview_share_link(
        self,
        id: str,
        share_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PreviewShareRevoked]:
        data = RunsClient.revoke_preview_share_link(
            self._client, id, share_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_runs_test_coverage(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RunQaCoverage]:
        data = RunsClient.get_runs_test_coverage(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def give_run_login_for_its_tests(
        self,
        id: str,
        *,
        email: str,
        password: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[QaLoginReceipt]:
        data = RunsClient.give_run_login_for_its_tests(
            self._client,
            id,
            email=email,
            password=password,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_runs_test_recordings(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RunRecordings]:
        data = RunsClient.list_runs_test_recordings(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def request_fixes_on_runs_pull_request(
        self,
        id: str,
        *,
        guidance: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Run]:
        data = RunsClient.request_fixes_on_runs_pull_request(
            self._client,
            id,
            **dict[str, Any](
                {k: v for k, v in {"guidance": guidance}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def run_finished_run_again(
        self,
        id: str,
        *,
        stream_id: str,
        capability: Optional[RerunRunDtoCapability] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Run]:
        data = RunsClient.run_finished_run_again(
            self._client,
            id,
            stream_id=stream_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"capability": capability}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_runs_timeline(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[RunTimelineEvent]]:
        data = RunsClient.get_runs_timeline(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def count_runs(
        self,
        *,
        organization_id: str,
        repository: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RunCounts]:
        data = RunsClient.count_runs(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"repository": repository, "search": search}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncRunsClient(RunsClient):
    """
    Async wrapper for RunsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawRunsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawRunsClient(self)

    def list_runs(
        self,
        *,
        organization_id: str,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        outcome: Optional[str] = SENTINEL,
        except_outcome: Optional[str] = SENTINEL,
        repository: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[RunListItem]]:  # type: ignore[override]
        """
        The organization's runs, newest first, a page at a time. For the next page, pass the `id` of the last run you have as `cursor`; a page shorter than `limit` is the last one.

        Parameters
        ----------
        organization_id : str
            The organization whose runs to read.

        cursor : typing.Optional[str]
            The `id` of the last run of the previous page.

        limit : typing.Optional[float]
            Runs per page, from 1 to 100. Defaults to 50.

        outcome : typing.Optional[str]
            Only runs with one of these outcomes, comma-separated (at most 20). A run's outcome is its pull requests' `merged` or `closed` once they have ended, and its status until then.

        except_outcome : typing.Optional[str]
            Only runs with none of these outcomes, comma-separated (at most 20).

        repository : typing.Optional[str]
            Exact owner/repo from PRs, routing or a single target.

        search : typing.Optional[str]
            Literal text in a run title or summary.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunListItem]
            One page of runs.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.list_runs(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                cursor="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                limit=8.08,
                outcome="merged,closed",
                except_outcome="cancelled,nothing_to_do",
                repository="repository",
                search="search",
            )


        asyncio.run(main())
        """
        return to_async(super().list_runs)(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "limit": limit,
                        "outcome": outcome,
                        "except_outcome": except_outcome,
                        "repository": repository,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def start_run(
        self,
        *,
        organization_id: str,
        stream_id: str,
        target_repos: Optional[List[str]] = SENTINEL,
        target_repo: Optional[str] = SENTINEL,
        capability: Optional[StartRunDtoCapability] = SENTINEL,
        task: Optional[StartRunTaskDto] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Run]:  # type: ignore[override]
        """
        Queues a run on the organization's repositories and answers at once. With a `task`, the run works on that task; without one, it looks through the organization's connected sources for a problem worth fixing. Follow it with `GET /runs/{id}` or `GET /runs/{id}/timeline`.

        A task start is safe to retry: the same `streamId` returns the run the first request started instead of starting another.

        Parameters
        ----------
        organization_id : str
            The organization the run belongs to.

        stream_id : str
            A UUID v4 you generate for this start. A start with a `task` is safe to retry with the same `streamId`: it returns the run the first request started.

        target_repos : typing.Optional[typing.Sequence[str]]
            Repositories (`owner/repo`) the run may change. It opens one pull request in each repository it actually changes. Defaults to the repositories selected in the organization's settings.

        target_repo : typing.Optional[str]
            Deprecated: use `targetRepos`. Ignored when `targetRepos` is present.

        capability : typing.Optional[StartRunDtoCapability]
            How much effort the run spends on each step: `low`, `medium`, `high` or `max`, or `auto` to size it from the problem. Defaults to the organization's setting (`medium` when none is set).

        task : typing.Optional[StartRunTaskDto]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run, queued.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.start_run(
                organization_id="f0172d76-9293-450c-83a3-679ffc6bae6d",
                stream_id="f643fb0f-8df0-4115-b53d-90ab77ef1ace",
                task={
                    "ref": "ENG-123",
                    "title": "Apply the discount code to the checkout total",
                    "detail": "detail"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().start_run)(
            organization_id=organization_id,
            stream_id=stream_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "target_repo": target_repo,
                        "capability": capability,
                        "task": task,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[RunDetail]:  # type: ignore[override]
        """
        The run as it stands now, with what to do about it when it did not finish cleanly (`remedy`) and what it was charged.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunDetail
            The run.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.get_run(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_run)(id, request_options=request_options)

    def get_who_sees_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[WorkAccess]:  # type: ignore[override]
        """
        The run’s visibility, what the organization may do with it, and every member and group it is shared with.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the run.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.get_who_sees_run(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_who_sees_run)(id, request_options=request_options)

    def change_who_sees_run(
        self,
        id: str,
        *,
        visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = SENTINEL,
        org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WorkAccess]:  # type: ignore[override]
        """
        Changes the run’s `visibility` or `orgAccess`; fields left out stay as they are. Its creator may change it, and so may someone whose role lets them act on everyone’s items of this kind; once the organization locks sharing, only someone who may change its settings can. Answers `404` where the organization has sharing turned off.

        Parameters
        ----------
        id : str
            The run id.

        visibility : typing.Optional[UpdateFactoryWorkAccessDtoVisibility]
            `org`: everyone in the organization sees it. `private`: only its creator and the people and groups it is shared with. `groups`: the same, meant for sharing with groups.

        org_access : typing.Optional[UpdateFactoryWorkAccessDtoOrgAccess]
            What the organization may do while the visibility is `org`: `edit` (act on it) or `view` (only read it).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the run now.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.change_who_sees_run(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().change_who_sees_run)(
            id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "visibility": visibility,
                        "org_access": org_access,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def share_run(
        self,
        id: str,
        *,
        grants: List[FactoryWorkGrantDto],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WorkAccess]:  # type: ignore[override]
        """
        Replaces every member and group the run is shared with. Each must belong to the organization. Its creator may change it, and so may someone whose role lets them act on everyone’s items of this kind; once the organization locks sharing, only someone who may change its settings can. Answers `404` where the organization has sharing turned off.

        Parameters
        ----------
        id : str
            The run id.

        grants : typing.Sequence[FactoryWorkGrantDto]
            Every member and group it is shared with; anyone left out loses access. An empty list removes every share.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the run now.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.share_run(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                grants=[
                    {
                        "principal_type": "user",
                        "principal_id": "ebdf685e-db96-4a74-bee8-0961be0479ac",
                        "access": "view"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().share_run)(
            id, grants=grants, request_options=request_options
        )

    def cancel_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[Run]:  # type: ignore[override]
        """
        Stops a queued or running run.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The cancelled run.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.cancel_run(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().cancel_run)(id, request_options=request_options)

    def get_runs_code_changes(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[RunFileDiff]]:  # type: ignore[override]
        """
        The changes in each of the run's pull requests, file by file, as GitHub has them now. Empty until the run opens a pull request.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunFileDiff]
            The changed files.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.get_runs_code_changes(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_runs_code_changes)(
            id, request_options=request_options
        )

    def get_sign_in_link_to_runs_preview(
        self,
        id: str,
        *,
        return_: Optional[Any] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PreviewAccess]:  # type: ignore[override]
        """
        A link that signs a browser in to the run's preview as you. Open it within a minute.

        Parameters
        ----------
        id : str
            The run id.

        return_ : typing.Optional[typing.Any]
            The path in the preview to land on, starting with `/`. Defaults to `/`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewAccess
            The sign-in link.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.get_sign_in_link_to_runs_preview(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                return_="",
            )


        asyncio.run(main())
        """
        return to_async(super().get_sign_in_link_to_runs_preview)(
            id,
            **dict[str, Any](
                {k: v for k, v in {"return_": return_}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def list_runs_preview_share_links(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[PreviewShare]]:  # type: ignore[override]
        """
        The links that still open the preview, newest first.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PreviewShare]
            The open links.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.list_runs_preview_share_links(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().list_runs_preview_share_links)(
            id, request_options=request_options
        )

    def share_runs_preview(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[PreviewShare]:  # type: ignore[override]
        """
        Makes a link that opens the run's preview for someone outside the organization, without an account. By default a link works for a week and a preview has at most 20 open links; answers `400` at that limit.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewShare
            The share link.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.share_runs_preview(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().share_runs_preview)(id, request_options=request_options)

    def revoke_preview_share_link(
        self,
        id: str,
        share_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PreviewShareRevoked]:  # type: ignore[override]
        """
        The link, and every browser it already signed in, stops opening the preview.

        Parameters
        ----------
        id : str
            The run id.

        share_id : str
            The share link id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PreviewShareRevoked
            The link is revoked.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.revoke_preview_share_link(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                share_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().revoke_preview_share_link)(
            id, share_id, request_options=request_options
        )

    def get_runs_test_coverage(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[RunQaCoverage]:  # type: ignore[override]
        """
        Every test scenario the run planned, by repository, with its result on the last commits the run pushed, and whether all the required ones passed.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunQaCoverage
            The coverage.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.get_runs_test_coverage(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_runs_test_coverage)(
            id, request_options=request_options
        )

    def give_run_login_for_its_tests(
        self,
        id: str,
        *,
        email: str,
        password: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[QaLoginReceipt]:  # type: ignore[override]
        """
        Stores, encrypted, the account the run's browser test signs in with, for the run's first repository; later runs on that repository use it too. A run waiting for a login picks it up, and one that stopped for want of a login continues (`resumed: true`).

        Parameters
        ----------
        id : str
            The run id.

        email : str
            The account the QA agent signs in as (email or username).

        password : str
            The password for that account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QaLoginReceipt
            The login is stored.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.give_run_login_for_its_tests(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        return to_async(super().give_run_login_for_its_tests)(
            id, email=email, password=password, request_options=request_options
        )

    def list_runs_test_recordings(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[RunRecordings]:  # type: ignore[override]
        """
        Videos of the run's browser and mobile test sessions, from its latest round of tests.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunRecordings
            The recordings.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.list_runs_test_recordings(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().list_runs_test_recordings)(
            id, request_options=request_options
        )

    def request_fixes_on_runs_pull_request(
        self,
        id: str,
        *,
        guidance: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Run]:  # type: ignore[override]
        """
        Sends a finished run back to work on the pull request it opened: it changes the branch, boots the preview and tests it again. Leave `guidance` empty to have it address the findings already on the pull request.

        Parameters
        ----------
        id : str
            The run id.

        guidance : typing.Optional[str]
            What to change, in the requester’s own words. Empty means the findings already disclosed on the pull request.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The run, queued again.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.request_fixes_on_runs_pull_request(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().request_fixes_on_runs_pull_request)(
            id,
            **dict[str, Any](
                {k: v for k, v in {"guidance": guidance}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def run_finished_run_again(
        self,
        id: str,
        *,
        stream_id: str,
        capability: Optional[RerunRunDtoCapability] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Run]:  # type: ignore[override]
        """
        Starts a new run for the same record and repositories as a finished one. The new run starts from the beginning and is told how the earlier one went; `rerunOf` on the new run names the earlier one.

        Parameters
        ----------
        id : str
            The run id.

        stream_id : str
            A UUID v4 you generate for the new run.

        capability : typing.Optional[RerunRunDtoCapability]
            Capability tier for the new run, or `auto`. Defaults to the organization's setting, not the tier of the run being repeated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Run
            The new run, queued.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.run_finished_run_again(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                stream_id="81bc5e22-8233-43d8-9e99-a02a4b036b03",
            )


        asyncio.run(main())
        """
        return to_async(super().run_finished_run_again)(
            id,
            stream_id=stream_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"capability": capability}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_runs_timeline(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[RunTimelineEvent]]:  # type: ignore[override]
        """
        Every event the run has recorded so far, in order. Poll it while the run is in progress, or read it once at the end.

        Parameters
        ----------
        id : str
            The run id.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RunTimelineEvent]
            The events.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.get_runs_timeline(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_runs_timeline)(id, request_options=request_options)

    def count_runs(
        self,
        *,
        organization_id: str,
        repository: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RunCounts]:  # type: ignore[override]
        """
        How many runs the organization has, in all and under each outcome `GET /runs` filters by.

        Parameters
        ----------
        organization_id : str
            The organization whose runs to read.

        repository : typing.Optional[str]
            Exact owner/repo from PRs, routing or a single target.

        search : typing.Optional[str]
            Literal text in a run title or summary.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RunCounts
            The counts.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.runs.count_runs(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                repository="repository",
                search="search",
            )


        asyncio.run(main())
        """
        return to_async(super().count_runs)(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"repository": repository, "search": search}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawRunsClient:
    """
    Async raw-response client for AsyncRunsClient.
    """

    def __init__(self, client: AsyncRunsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_runs(
        self,
        *,
        organization_id: str,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        outcome: Optional[str] = SENTINEL,
        except_outcome: Optional[str] = SENTINEL,
        repository: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[RunListItem]]:
        data = await AsyncRunsClient.list_runs(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "limit": limit,
                        "outcome": outcome,
                        "except_outcome": except_outcome,
                        "repository": repository,
                        "search": search,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def start_run(
        self,
        *,
        organization_id: str,
        stream_id: str,
        target_repos: Optional[List[str]] = SENTINEL,
        target_repo: Optional[str] = SENTINEL,
        capability: Optional[StartRunDtoCapability] = SENTINEL,
        task: Optional[StartRunTaskDto] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Run]:
        data = await AsyncRunsClient.start_run(
            self._client,
            organization_id=organization_id,
            stream_id=stream_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "target_repo": target_repo,
                        "capability": capability,
                        "task": task,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RunDetail]:
        data = await AsyncRunsClient.get_run(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_who_sees_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[WorkAccess]:
        data = await AsyncRunsClient.get_who_sees_run(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def change_who_sees_run(
        self,
        id: str,
        *,
        visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = SENTINEL,
        org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkAccess]:
        data = await AsyncRunsClient.change_who_sees_run(
            self._client,
            id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "visibility": visibility,
                        "org_access": org_access,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def share_run(
        self,
        id: str,
        *,
        grants: List[FactoryWorkGrantDto],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkAccess]:
        data = await AsyncRunsClient.share_run(
            self._client, id, grants=grants, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def cancel_run(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Run]:
        data = await AsyncRunsClient.cancel_run(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_runs_code_changes(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[RunFileDiff]]:
        data = await AsyncRunsClient.get_runs_code_changes(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_sign_in_link_to_runs_preview(
        self,
        id: str,
        *,
        return_: Optional[Any] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PreviewAccess]:
        data = await AsyncRunsClient.get_sign_in_link_to_runs_preview(
            self._client,
            id,
            **dict[str, Any](
                {k: v for k, v in {"return_": return_}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_runs_preview_share_links(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[PreviewShare]]:
        data = await AsyncRunsClient.list_runs_preview_share_links(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def share_runs_preview(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PreviewShare]:
        data = await AsyncRunsClient.share_runs_preview(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def revoke_preview_share_link(
        self,
        id: str,
        share_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PreviewShareRevoked]:
        data = await AsyncRunsClient.revoke_preview_share_link(
            self._client, id, share_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_runs_test_coverage(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RunQaCoverage]:
        data = await AsyncRunsClient.get_runs_test_coverage(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def give_run_login_for_its_tests(
        self,
        id: str,
        *,
        email: str,
        password: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[QaLoginReceipt]:
        data = await AsyncRunsClient.give_run_login_for_its_tests(
            self._client,
            id,
            email=email,
            password=password,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_runs_test_recordings(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[RunRecordings]:
        data = await AsyncRunsClient.list_runs_test_recordings(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def request_fixes_on_runs_pull_request(
        self,
        id: str,
        *,
        guidance: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Run]:
        data = await AsyncRunsClient.request_fixes_on_runs_pull_request(
            self._client,
            id,
            **dict[str, Any](
                {k: v for k, v in {"guidance": guidance}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def run_finished_run_again(
        self,
        id: str,
        *,
        stream_id: str,
        capability: Optional[RerunRunDtoCapability] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Run]:
        data = await AsyncRunsClient.run_finished_run_again(
            self._client,
            id,
            stream_id=stream_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"capability": capability}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_runs_timeline(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[RunTimelineEvent]]:
        data = await AsyncRunsClient.get_runs_timeline(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def count_runs(
        self,
        *,
        organization_id: str,
        repository: Optional[str] = SENTINEL,
        search: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RunCounts]:
        data = await AsyncRunsClient.count_runs(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"repository": repository, "search": search}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
