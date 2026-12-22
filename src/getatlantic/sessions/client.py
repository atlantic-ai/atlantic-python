from typing import Any, Optional, cast as _typing_cast, Generator, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import (
    BeginFactorySessionAttachmentDto,
    DecideFactorySessionApprovalDto,
    DecideFactorySessionApprovalDtoDecision,
    Error,
    FactoryWorkGrantDto,
    ReplaceFactoryWorkGrantsDto,
    SendFactorySessionMessageDto,
    Session,
    SessionAttachment,
    SessionAttachmentLink,
    SessionAttachmentUpload,
    SessionSummary,
    StartFactorySessionDto,
    StartFactorySessionDtoAutonomy,
    StartFactorySessionDtoCapability,
    StopFactorySessionDto,
    UpdateFactorySessionDto,
    UpdateFactorySessionDtoAutonomy,
    UpdateFactorySessionDtoCapability,
    UpdateFactoryWorkAccessDto,
    UpdateFactoryWorkAccessDtoOrgAccess,
    UpdateFactoryWorkAccessDtoVisibility,
    UploadImageForMessageRequest,
    WorkAccess,
)
from ..net.transport.serializer import Serializer
from ..net.transport.response import deserialize_sse_event
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import AtlanticEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncGenerator
import asyncio
import threading


class SessionsClient(BaseService):
    """
    Fern-style resource client for SessionsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_sessions_config: SdkConfig = {}
        self._start_session_config: SdkConfig = {}
        self._get_session_config: SdkConfig = {}
        self._change_session_config: SdkConfig = {}
        self._get_who_sees_session_config: SdkConfig = {}
        self._change_who_sees_session_config: SdkConfig = {}
        self._share_session_config: SdkConfig = {}
        self._approve_or_decline_proposed_change_config: SdkConfig = {}
        self._get_download_link_for_file_config: SdkConfig = {}
        self._follow_agents_answer_config: SdkConfig = {}
        self._send_message_config: SdkConfig = {}
        self._stop_agent_config: SdkConfig = {}
        self._upload_image_for_message_config: SdkConfig = {}
        self._finish_uploading_file_config: SdkConfig = {}
        self._start_uploading_file_config: SdkConfig = {}

    def set_list_sessions_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_sessions.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_sessions_config = config
        return self

    def set_start_session_config(self, config: SdkConfig):
        """
        Sets method-level configuration for start_session.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._start_session_config = config
        return self

    def set_get_session_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_session.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_session_config = config
        return self

    def set_change_session_config(self, config: SdkConfig):
        """
        Sets method-level configuration for change_session.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._change_session_config = config
        return self

    def set_get_who_sees_session_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_who_sees_session.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_who_sees_session_config = config
        return self

    def set_change_who_sees_session_config(self, config: SdkConfig):
        """
        Sets method-level configuration for change_who_sees_session.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._change_who_sees_session_config = config
        return self

    def set_share_session_config(self, config: SdkConfig):
        """
        Sets method-level configuration for share_session.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._share_session_config = config
        return self

    def set_approve_or_decline_proposed_change_config(self, config: SdkConfig):
        """
        Sets method-level configuration for approve_or_decline_proposed_change.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._approve_or_decline_proposed_change_config = config
        return self

    def set_get_download_link_for_file_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_download_link_for_file.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_download_link_for_file_config = config
        return self

    def set_follow_agents_answer_config(self, config: SdkConfig):
        """
        Sets method-level configuration for follow_agents_answer.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._follow_agents_answer_config = config
        return self

    def set_send_message_config(self, config: SdkConfig):
        """
        Sets method-level configuration for send_message.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._send_message_config = config
        return self

    def set_stop_agent_config(self, config: SdkConfig):
        """
        Sets method-level configuration for stop_agent.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._stop_agent_config = config
        return self

    def set_upload_image_for_message_config(self, config: SdkConfig):
        """
        Sets method-level configuration for upload_image_for_message.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._upload_image_for_message_config = config
        return self

    def set_finish_uploading_file_config(self, config: SdkConfig):
        """
        Sets method-level configuration for finish_uploading_file.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._finish_uploading_file_config = config
        return self

    def set_start_uploading_file_config(self, config: SdkConfig):
        """
        Sets method-level configuration for start_uploading_file.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._start_uploading_file_config = config
        return self

    @property
    def with_raw_response(self) -> "RawSessionsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawSessionsClient(self)

    @cast_models
    def list_sessions(
        self,
        *,
        organization_id: str,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> List[SessionSummary]:
        """
        The organization’s sessions, most recent activity first, without their threads. To read the next page, pass the `id` of the last session you have as `cursor`; a page shorter than `limit` is the last.

        Parameters
        ----------
        organization_id : str
            The organization.

        cursor : typing.Optional[str]
            The `id` of the last session of the page before.

        limit : typing.Optional[float]
            Sessions per page, 1 to 100. Default 50.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SessionSummary]
            One page of sessions.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.list_sessions(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            cursor="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            limit=5.04,
        )
        """

        Validator(str).validate(organization_id, "organization_id")
        Validator(str).is_optional().validate(cursor, "cursor")
        Validator(float).is_optional().validate(limit, "limit")

        resolved_config = self._get_resolved_config(
            self._list_sessions_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_query("organizationId", organization_id)
            .add_query("cursor", cursor)
            .add_query("limit", limit)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            List[SessionSummary],
            (
                [
                    SessionSummary.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[SessionSummary],
                    (response if isinstance(response, list) else []),
                )
            ),
        )

    @cast_models
    def start_session(
        self,
        *,
        organization_id: str,
        prompt: str,
        target_repos: Optional[List[str]] = SENTINEL,
        capability: Optional[StartFactorySessionDtoCapability] = SENTINEL,
        autonomy: Optional[StartFactorySessionDtoAutonomy] = SENTINEL,
        attachment_ids: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Session:
        """
        Starts a conversation with the agent and sends its first message; the agent starts answering at once. The agent reads the organization’s settings, sources, runs and code, and when asked starts runs, asks for fixes on pull requests or turns watching on. With `autonomy: ask` (the default) each such change waits for a member’s approval (`POST /sessions/{id}/approvals/{eventId}`); with `auto` it is made at once.

        Follow the answer with `GET /sessions/{id}/live`, or read `GET /sessions/{id}` until `working` is false. Refused when a repository is not among the organization’s, or when the organization’s plan allows no more work.

        Parameters
        ----------
        organization_id : str
            Organization the session belongs to

        prompt : str
            The first message. Its first line becomes the session title.

        target_repos : typing.Optional[typing.Sequence[str]]
            Repositories the session’s runs may change, each `owner/repo`. Absent or empty uses the organization’s own selection.

        capability : typing.Optional[StartFactorySessionDtoCapability]
            Capability tier for the runs the session starts, or `auto`. Absent follows the organization’s preset.

        autonomy : typing.Optional[StartFactorySessionDtoAutonomy]
            `ask` (default): every change the agent proposes waits for a member’s approval. `auto`: changes are made at once.

        attachment_ids : typing.Optional[typing.Sequence[str]]
            Files uploaded with `POST /sessions/attachments/uploads` that ride on this message.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session, with the first message in its thread. `working` is true while the agent answers.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.start_session(
            organization_id="cff297ed-d079-4bad-9667-34578ef462db",
            prompt="prompt",
        )
        """

        resolved_config = self._get_resolved_config(
            self._start_session_config, request_options
        )

        request_body = StartFactorySessionDto(
            organization_id=organization_id,
            prompt=prompt,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "capability": capability,
                        "autonomy": autonomy,
                        "attachment_ids": attachment_ids,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(StartFactorySessionDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions",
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
            Session,
            (
                None
                if response in (b"", "")
                else (
                    Session.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Session, response)
                )
            ),
        )

    @cast_models
    def get_session(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Session:
        """
        The session with its whole thread, the runs it started or acted on, and the pull requests it opened.

        Parameters
        ----------
        id : str
            The session.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.get_session(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._get_session_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}",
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
            Session,
            (
                None
                if response in (b"", "")
                else (
                    Session.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Session, response)
                )
            ),
        )

    @cast_models
    def change_session(
        self,
        id: str,
        *,
        target_repos: Optional[List[str]] = SENTINEL,
        capability: Optional[UpdateFactorySessionDtoCapability] = SENTINEL,
        autonomy: Optional[UpdateFactorySessionDtoAutonomy] = SENTINEL,
        add_repos: Optional[List[str]] = SENTINEL,
        remove_repos: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Session:
        """
        Changes the session’s `autonomy`, its `capability`, or the repositories its runs may change. Fields left out stay as they are; an empty `targetRepos` goes back to the organization’s own selection. `addRepos` and `removeRepos` change the list as it is now, keeping what another member changed meanwhile. Refused when a repository is not among the organization’s.

        Parameters
        ----------
        id : str
            The session.

        target_repos : typing.Optional[typing.Sequence[str]]
            Repositories the session’s runs may change, each `owner/repo`. Absent or empty uses the organization’s own selection.

        capability : typing.Optional[UpdateFactorySessionDtoCapability]
            Capability tier for the runs the session starts, or `auto`. Absent follows the organization’s preset.

        autonomy : typing.Optional[UpdateFactorySessionDtoAutonomy]
            `ask` (default): every change the agent proposes waits for a member’s approval. `auto`: changes are made at once.

        add_repos : typing.Optional[typing.Sequence[str]]
            Repositories to add to the session’s own list, kept with whatever else is on it now (another member may have changed it since you read it). Not with `targetRepos`.

        remove_repos : typing.Optional[typing.Sequence[str]]
            Repositories to take off the session’s own list; taking off the last one goes back to the organization’s selection. Not with `targetRepos`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session as it is now.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.change_session(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._change_session_config, request_options
        )

        request_body = UpdateFactorySessionDto(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "capability": capability,
                        "autonomy": autonomy,
                        "add_repos": add_repos,
                        "remove_repos": remove_repos,
                    }.items()
                    if v is not SENTINEL
                }
            )
        )
        Validator(UpdateFactorySessionDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}",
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
            Session,
            (
                None
                if response in (b"", "")
                else (
                    Session.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Session, response)
                )
            ),
        )

    @cast_models
    def get_who_sees_session(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> WorkAccess:
        """
        The session’s visibility, what the organization may do with it, and every member and group it is shared with.

        Parameters
        ----------
        id : str
            The session.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the session.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.get_who_sees_session(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._get_who_sees_session_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}/access",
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
    def change_who_sees_session(
        self,
        id: str,
        *,
        visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = SENTINEL,
        org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> WorkAccess:
        """
        Changes the session’s `visibility` or `orgAccess`; fields left out stay as they are. Its creator may change it, and so may someone whose role lets them act on everyone’s items of this kind; once the organization locks sharing, only someone who may change its settings can. Answers `404` where the organization has sharing turned off.

        Parameters
        ----------
        id : str
            The session.

        visibility : typing.Optional[UpdateFactoryWorkAccessDtoVisibility]
            `org`: everyone in the organization sees it. `private`: only its creator and the people and groups it is shared with. `groups`: the same, meant for sharing with groups.

        org_access : typing.Optional[UpdateFactoryWorkAccessDtoOrgAccess]
            What the organization may do while the visibility is `org`: `edit` (act on it) or `view` (only read it).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the session now.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.change_who_sees_session(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._change_who_sees_session_config, request_options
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
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}/access",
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
    def share_session(
        self,
        id: str,
        *,
        grants: List[FactoryWorkGrantDto],
        request_options: Optional[RequestOptions] = None,
    ) -> WorkAccess:
        """
        Replaces every member and group the session is shared with. Each must belong to the organization. Its creator may change it, and so may someone whose role lets them act on everyone’s items of this kind; once the organization locks sharing, only someone who may change its settings can. Answers `404` where the organization has sharing turned off.

        Parameters
        ----------
        id : str
            The session.

        grants : typing.Sequence[FactoryWorkGrantDto]
            Every member and group it is shared with; anyone left out loses access. An empty list removes every share.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the session now.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.share_session(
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
            self._share_session_config, request_options
        )

        request_body = ReplaceFactoryWorkGrantsDto(grants=grants)
        Validator(ReplaceFactoryWorkGrantsDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}/access/grants",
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
    def approve_or_decline_proposed_change(
        self,
        id: str,
        event_id: str,
        *,
        decision: DecideFactorySessionApprovalDtoDecision,
        request_options: Optional[RequestOptions] = None,
    ) -> Session:
        """
        Decides an `approval` entry the agent added under `autonomy: ask`. `approve` makes the change at once, as the member the key acts for, and records what it did in the entry’s `output` (or `status: failed` and why); `decline` leaves it undone. Once no other change waits for a decision, the agent carries on; decided while it answers, it reads the decision after that answer. Refused with `409` when the change was already decided, and with `403` on an MCP command’s card decided by anyone but the member who ran the command.

        Parameters
        ----------
        id : str
            The session.

        event_id : str
            The `approval` entry, from the session’s `events`.

        decision : DecideFactorySessionApprovalDtoDecision
            `approve` makes the change; `decline` leaves it undone.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session as it is now.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.approve_or_decline_proposed_change(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            event_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            decision="approve",
        )
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(event_id, "event_id")

        resolved_config = self._get_resolved_config(
            self._approve_or_decline_proposed_change_config, request_options
        )

        request_body = DecideFactorySessionApprovalDto(decision=decision)
        Validator(DecideFactorySessionApprovalDto).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}/approvals/{{eventId}}",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_path("eventId", event_id)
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
            Session,
            (
                None
                if response in (b"", "")
                else (
                    Session.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Session, response)
                )
            ),
        )

    @cast_models
    def get_download_link_for_file(
        self,
        id: str,
        attachment_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> SessionAttachmentLink:
        """
        A link that downloads one file a message of this session carries. It works for a few minutes; ask again for a new one.

        Parameters
        ----------
        id : str
            The session.

        attachment_id : str
            The file, from a message’s `attachments`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionAttachmentLink
            The download link.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.get_download_link_for_file(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            attachment_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(attachment_id, "attachment_id")

        resolved_config = self._get_resolved_config(
            self._get_download_link_for_file_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}/attachments/{{attachmentId}}/link",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("id", id)
            .add_path("attachmentId", attachment_id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            SessionAttachmentLink,
            (
                None
                if response in (b"", "")
                else (
                    SessionAttachmentLink.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SessionAttachmentLink, response)
                )
            ),
        )

    @cast_models
    def follow_agents_answer(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Generator[str, None, None]:
        """
        Streams the agent’s answer as it is written, as server-sent events. Each event is named by its type, and its `data` is JSON carrying the same `type`:

        - `draft` (`text`): the current step’s text so far, sent first when you join mid-answer.
        - `text` (`offset`, `text`): more text; `offset` is where it starts in the current step’s text.
        - `step`: the step’s text is in the thread now (`GET /sessions/{id}`); the next text starts a new step.
        - `reset`: drop the current step’s text; it is written again.
        - `end`: the answer is finished.

        Comment lines (`: heartbeat`) keep the connection open. The stream closes after `end`, at once when the agent is not answering, and after a time limit; then read the session for the result.

        Parameters
        ----------
        id : str
            The session.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Iterator[str]
            Server-sent events until the answer ends.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        response = client.sessions.follow_agents_answer(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._follow_agents_answer_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}/live",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_header("Accept", "text/event-stream")
            .add_path("id", id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("GET")
        )

        for response, status, content in self.stream_request(serialized_request):
            yield response

    @cast_models
    def send_message(
        self,
        id: str,
        *,
        body: str,
        attachment_ids: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Session:
        """
        Adds a message to the thread; the agent starts answering it at once. Follow the answer with `GET /sessions/{id}/live`. Sent while the agent is answering, the message waits in the thread with `status: queued` and the agent answers it as soon as the current answer ends. Refused when the organization’s plan allows no more work.

        Parameters
        ----------
        id : str
            The session.

        body : str
            The message.

        attachment_ids : typing.Optional[typing.Sequence[str]]
            Files uploaded with `POST /sessions/attachments/uploads` that ride on this message.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session, with the message in its thread. `working` is true while the agent answers.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.send_message(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            body="body",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._send_message_config, request_options
        )

        request_body = SendFactorySessionMessageDto(
            body=body,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"attachment_ids": attachment_ids}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(SendFactorySessionMessageDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}/messages",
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
            Session,
            (
                None
                if response in (b"", "")
                else (
                    Session.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Session, response)
                )
            ),
        )

    @cast_models
    def stop_agent(
        self,
        id: str,
        *,
        turn_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Session:
        """
        Stops the answer the agent is writing; a notice in the thread says who stopped it. Messages that waited for it stay in the thread, read with the next message. Does nothing when the agent is not answering. Pass the `turnId` you read: when that answer has ended and a newer one is running, nothing is stopped and the request is refused with `409`. Runs the session started keep going.

        Parameters
        ----------
        id : str
            The session.

        turn_id : typing.Optional[str]
            The answer to stop, the session’s `turnId` as you last read it. When that answer has ended and a newer one is running, nothing is stopped and the request is refused with `409`. Absent stops whatever is running.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session as it is now.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.stop_agent(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._stop_agent_config, request_options
        )

        request_body = StopFactorySessionDto(
            **dict[str, Any](
                {k: v for k, v in {"turn_id": turn_id}.items() if v is not SENTINEL}
            )
        )
        Validator(StopFactorySessionDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/{{id}}/stop",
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
            Session,
            (
                None
                if response in (b"", "")
                else (
                    Session.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Session, response)
                )
            ),
        )

    @cast_models
    def upload_image_for_message(
        self,
        *,
        file: bytes,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> SessionAttachment:
        """
        Uploads one PNG, JPEG, WebP or GIF image of up to 3.75 MB, as the `file` field of a multipart form. Send its `id` in the `attachmentIds` of the message it goes with. What the image is is read from its bytes, whatever the request says. For any other file, or a larger one, use `POST /sessions/attachments/uploads`. Refused while you have too many files uploaded and not yet sent.

        Parameters
        ----------
        file : core.File

        organization_id : str
            The organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionAttachment
            The image, ready to send with a message.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.upload_image_for_message(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            file="file",
        )
        """

        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._upload_image_for_message_config, request_options
        )

        request_body = UploadImageForMessageRequest(file=file)
        Validator(UploadImageForMessageRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/attachments",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_query("organizationId", organization_id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("POST")
            .set_body(request_body, "multipart/form-data")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            SessionAttachment,
            (
                None
                if response in (b"", "")
                else (
                    SessionAttachment.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SessionAttachment, response)
                )
            ),
        )

    @cast_models
    def finish_uploading_file(
        self,
        attachment_id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> SessionAttachment:
        """
        Records a file whose bytes were put with the grant from `POST /sessions/attachments/uploads`: its size and type are read from what was stored. Refused when no bytes arrived; start the upload again. Calling it again for a completed file returns the same file.

        Parameters
        ----------
        attachment_id : str
            The file, as its upload returned it.

        organization_id : str
            The organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionAttachment
            The file, ready to send with a message.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.finish_uploading_file(
            attachment_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(attachment_id, "attachment_id")
        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._finish_uploading_file_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/attachments/{{attachmentId}}/complete",
                [self.get_api_key(resolved_config)],
                resolved_config,
            )
            .add_path("attachmentId", attachment_id)
            .add_query("organizationId", organization_id)
            .add_error(400, Error)
            .add_error(401, Error)
            .add_error(404, Error)
            .add_error(429, Error)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            SessionAttachment,
            (
                None
                if response in (b"", "")
                else (
                    SessionAttachment.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SessionAttachment, response)
                )
            ),
        )

    @cast_models
    def start_uploading_file(
        self,
        *,
        organization_id: str,
        name: str,
        bytes: float,
        request_options: Optional[RequestOptions] = None,
    ) -> SessionAttachmentUpload:
        """
        A file of any type, up to 512 MB, is uploaded in three steps:

        1. Call this with the file’s name and exact size. You get the file’s `id` and an `upload` grant.
        2. `PUT` the bytes to `upload.url` with every header in `upload.headers`, within a few minutes. The bytes go straight to storage, not through this API.
        3. Call `POST /sessions/attachments/{attachmentId}/complete`.

        Then send the `id` in the `attachmentIds` of a message. A file that is never sent is deleted after a while. Refused while you have too many files uploaded and not yet sent.

        Parameters
        ----------
        organization_id : str
            Organization the file is attached in

        name : str
            The file’s own name, shown to members

        bytes : float
            The file’s exact size; the upload must send this many bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionAttachmentUpload
            The file, at 0 bytes, and where to put its bytes.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.sessions.start_uploading_file(
            organization_id="3065843a-ead4-4cbe-924c-c8ebbaaf55ee",
            name="name",
            bytes=475960395.89,
        )
        """

        resolved_config = self._get_resolved_config(
            self._start_uploading_file_config, request_options
        )

        request_body = BeginFactorySessionAttachmentDto(
            organization_id=organization_id, name=name, bytes=bytes
        )
        Validator(BeginFactorySessionAttachmentDto).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/sessions/attachments/uploads",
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
            SessionAttachmentUpload,
            (
                None
                if response in (b"", "")
                else (
                    SessionAttachmentUpload.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SessionAttachmentUpload, response)
                )
            ),
        )


class RawSessionsClient:
    """
    Raw-response client for SessionsClient.

    Each method delegates to the matching :class:`SessionsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: SessionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_sessions(
        self,
        *,
        organization_id: str,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[SessionSummary]]:
        data = SessionsClient.list_sessions(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"cursor": cursor, "limit": limit}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def start_session(
        self,
        *,
        organization_id: str,
        prompt: str,
        target_repos: Optional[List[str]] = SENTINEL,
        capability: Optional[StartFactorySessionDtoCapability] = SENTINEL,
        autonomy: Optional[StartFactorySessionDtoAutonomy] = SENTINEL,
        attachment_ids: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = SessionsClient.start_session(
            self._client,
            organization_id=organization_id,
            prompt=prompt,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "capability": capability,
                        "autonomy": autonomy,
                        "attachment_ids": attachment_ids,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_session(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Session]:
        data = SessionsClient.get_session(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def change_session(
        self,
        id: str,
        *,
        target_repos: Optional[List[str]] = SENTINEL,
        capability: Optional[UpdateFactorySessionDtoCapability] = SENTINEL,
        autonomy: Optional[UpdateFactorySessionDtoAutonomy] = SENTINEL,
        add_repos: Optional[List[str]] = SENTINEL,
        remove_repos: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = SessionsClient.change_session(
            self._client,
            id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "capability": capability,
                        "autonomy": autonomy,
                        "add_repos": add_repos,
                        "remove_repos": remove_repos,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_who_sees_session(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[WorkAccess]:
        data = SessionsClient.get_who_sees_session(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def change_who_sees_session(
        self,
        id: str,
        *,
        visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = SENTINEL,
        org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkAccess]:
        data = SessionsClient.change_who_sees_session(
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

    def share_session(
        self,
        id: str,
        *,
        grants: List[FactoryWorkGrantDto],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkAccess]:
        data = SessionsClient.share_session(
            self._client, id, grants=grants, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def approve_or_decline_proposed_change(
        self,
        id: str,
        event_id: str,
        *,
        decision: DecideFactorySessionApprovalDtoDecision,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = SessionsClient.approve_or_decline_proposed_change(
            self._client,
            id,
            event_id,
            decision=decision,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_download_link_for_file(
        self,
        id: str,
        attachment_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionAttachmentLink]:
        data = SessionsClient.get_download_link_for_file(
            self._client, id, attachment_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def follow_agents_answer(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Generator[str, None, None]]:
        _call_client = self._client._for_one_call()
        data = SessionsClient.follow_agents_answer(
            _call_client, id, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    def send_message(
        self,
        id: str,
        *,
        body: str,
        attachment_ids: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = SessionsClient.send_message(
            self._client,
            id,
            body=body,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"attachment_ids": attachment_ids}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def stop_agent(
        self,
        id: str,
        *,
        turn_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = SessionsClient.stop_agent(
            self._client,
            id,
            **dict[str, Any](
                {k: v for k, v in {"turn_id": turn_id}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def upload_image_for_message(
        self,
        *,
        file: bytes,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionAttachment]:
        data = SessionsClient.upload_image_for_message(
            self._client,
            file=file,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def finish_uploading_file(
        self,
        attachment_id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionAttachment]:
        data = SessionsClient.finish_uploading_file(
            self._client,
            attachment_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def start_uploading_file(
        self,
        *,
        organization_id: str,
        name: str,
        bytes: float,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionAttachmentUpload]:
        data = SessionsClient.start_uploading_file(
            self._client,
            organization_id=organization_id,
            name=name,
            bytes=bytes,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncSessionsClient(SessionsClient):
    """
    Async wrapper for SessionsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawSessionsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawSessionsClient(self)

    def list_sessions(
        self,
        *,
        organization_id: str,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[List[SessionSummary]]:  # type: ignore[override]
        """
        The organization’s sessions, most recent activity first, without their threads. To read the next page, pass the `id` of the last session you have as `cursor`; a page shorter than `limit` is the last.

        Parameters
        ----------
        organization_id : str
            The organization.

        cursor : typing.Optional[str]
            The `id` of the last session of the page before.

        limit : typing.Optional[float]
            Sessions per page, 1 to 100. Default 50.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SessionSummary]
            One page of sessions.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.list_sessions(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                cursor="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                limit=5.04,
            )


        asyncio.run(main())
        """
        return to_async(super().list_sessions)(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"cursor": cursor, "limit": limit}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def start_session(
        self,
        *,
        organization_id: str,
        prompt: str,
        target_repos: Optional[List[str]] = SENTINEL,
        capability: Optional[StartFactorySessionDtoCapability] = SENTINEL,
        autonomy: Optional[StartFactorySessionDtoAutonomy] = SENTINEL,
        attachment_ids: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Session]:  # type: ignore[override]
        """
        Starts a conversation with the agent and sends its first message; the agent starts answering at once. The agent reads the organization’s settings, sources, runs and code, and when asked starts runs, asks for fixes on pull requests or turns watching on. With `autonomy: ask` (the default) each such change waits for a member’s approval (`POST /sessions/{id}/approvals/{eventId}`); with `auto` it is made at once.

        Follow the answer with `GET /sessions/{id}/live`, or read `GET /sessions/{id}` until `working` is false. Refused when a repository is not among the organization’s, or when the organization’s plan allows no more work.

        Parameters
        ----------
        organization_id : str
            Organization the session belongs to

        prompt : str
            The first message. Its first line becomes the session title.

        target_repos : typing.Optional[typing.Sequence[str]]
            Repositories the session’s runs may change, each `owner/repo`. Absent or empty uses the organization’s own selection.

        capability : typing.Optional[StartFactorySessionDtoCapability]
            Capability tier for the runs the session starts, or `auto`. Absent follows the organization’s preset.

        autonomy : typing.Optional[StartFactorySessionDtoAutonomy]
            `ask` (default): every change the agent proposes waits for a member’s approval. `auto`: changes are made at once.

        attachment_ids : typing.Optional[typing.Sequence[str]]
            Files uploaded with `POST /sessions/attachments/uploads` that ride on this message.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session, with the first message in its thread. `working` is true while the agent answers.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.start_session(
                organization_id="cff297ed-d079-4bad-9667-34578ef462db",
                prompt="prompt",
            )


        asyncio.run(main())
        """
        return to_async(super().start_session)(
            organization_id=organization_id,
            prompt=prompt,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "capability": capability,
                        "autonomy": autonomy,
                        "attachment_ids": attachment_ids,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_session(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[Session]:  # type: ignore[override]
        """
        The session with its whole thread, the runs it started or acted on, and the pull requests it opened.

        Parameters
        ----------
        id : str
            The session.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.get_session(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_session)(id, request_options=request_options)

    def change_session(
        self,
        id: str,
        *,
        target_repos: Optional[List[str]] = SENTINEL,
        capability: Optional[UpdateFactorySessionDtoCapability] = SENTINEL,
        autonomy: Optional[UpdateFactorySessionDtoAutonomy] = SENTINEL,
        add_repos: Optional[List[str]] = SENTINEL,
        remove_repos: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Session]:  # type: ignore[override]
        """
        Changes the session’s `autonomy`, its `capability`, or the repositories its runs may change. Fields left out stay as they are; an empty `targetRepos` goes back to the organization’s own selection. `addRepos` and `removeRepos` change the list as it is now, keeping what another member changed meanwhile. Refused when a repository is not among the organization’s.

        Parameters
        ----------
        id : str
            The session.

        target_repos : typing.Optional[typing.Sequence[str]]
            Repositories the session’s runs may change, each `owner/repo`. Absent or empty uses the organization’s own selection.

        capability : typing.Optional[UpdateFactorySessionDtoCapability]
            Capability tier for the runs the session starts, or `auto`. Absent follows the organization’s preset.

        autonomy : typing.Optional[UpdateFactorySessionDtoAutonomy]
            `ask` (default): every change the agent proposes waits for a member’s approval. `auto`: changes are made at once.

        add_repos : typing.Optional[typing.Sequence[str]]
            Repositories to add to the session’s own list, kept with whatever else is on it now (another member may have changed it since you read it). Not with `targetRepos`.

        remove_repos : typing.Optional[typing.Sequence[str]]
            Repositories to take off the session’s own list; taking off the last one goes back to the organization’s selection. Not with `targetRepos`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session as it is now.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.change_session(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().change_session)(
            id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "capability": capability,
                        "autonomy": autonomy,
                        "add_repos": add_repos,
                        "remove_repos": remove_repos,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_who_sees_session(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[WorkAccess]:  # type: ignore[override]
        """
        The session’s visibility, what the organization may do with it, and every member and group it is shared with.

        Parameters
        ----------
        id : str
            The session.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the session.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.get_who_sees_session(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_who_sees_session)(
            id, request_options=request_options
        )

    def change_who_sees_session(
        self,
        id: str,
        *,
        visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = SENTINEL,
        org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WorkAccess]:  # type: ignore[override]
        """
        Changes the session’s `visibility` or `orgAccess`; fields left out stay as they are. Its creator may change it, and so may someone whose role lets them act on everyone’s items of this kind; once the organization locks sharing, only someone who may change its settings can. Answers `404` where the organization has sharing turned off.

        Parameters
        ----------
        id : str
            The session.

        visibility : typing.Optional[UpdateFactoryWorkAccessDtoVisibility]
            `org`: everyone in the organization sees it. `private`: only its creator and the people and groups it is shared with. `groups`: the same, meant for sharing with groups.

        org_access : typing.Optional[UpdateFactoryWorkAccessDtoOrgAccess]
            What the organization may do while the visibility is `org`: `edit` (act on it) or `view` (only read it).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the session now.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.change_who_sees_session(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().change_who_sees_session)(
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

    def share_session(
        self,
        id: str,
        *,
        grants: List[FactoryWorkGrantDto],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[WorkAccess]:  # type: ignore[override]
        """
        Replaces every member and group the session is shared with. Each must belong to the organization. Its creator may change it, and so may someone whose role lets them act on everyone’s items of this kind; once the organization locks sharing, only someone who may change its settings can. Answers `404` where the organization has sharing turned off.

        Parameters
        ----------
        id : str
            The session.

        grants : typing.Sequence[FactoryWorkGrantDto]
            Every member and group it is shared with; anyone left out loses access. An empty list removes every share.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WorkAccess
            Who sees the session now.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.share_session(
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
        return to_async(super().share_session)(
            id, grants=grants, request_options=request_options
        )

    def approve_or_decline_proposed_change(
        self,
        id: str,
        event_id: str,
        *,
        decision: DecideFactorySessionApprovalDtoDecision,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Session]:  # type: ignore[override]
        """
        Decides an `approval` entry the agent added under `autonomy: ask`. `approve` makes the change at once, as the member the key acts for, and records what it did in the entry’s `output` (or `status: failed` and why); `decline` leaves it undone. Once no other change waits for a decision, the agent carries on; decided while it answers, it reads the decision after that answer. Refused with `409` when the change was already decided, and with `403` on an MCP command’s card decided by anyone but the member who ran the command.

        Parameters
        ----------
        id : str
            The session.

        event_id : str
            The `approval` entry, from the session’s `events`.

        decision : DecideFactorySessionApprovalDtoDecision
            `approve` makes the change; `decline` leaves it undone.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session as it is now.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.approve_or_decline_proposed_change(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                event_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                decision="approve",
            )


        asyncio.run(main())
        """
        return to_async(super().approve_or_decline_proposed_change)(
            id, event_id, decision=decision, request_options=request_options
        )

    def get_download_link_for_file(
        self,
        id: str,
        attachment_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SessionAttachmentLink]:  # type: ignore[override]
        """
        A link that downloads one file a message of this session carries. It works for a few minutes; ask again for a new one.

        Parameters
        ----------
        id : str
            The session.

        attachment_id : str
            The file, from a message’s `attachments`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionAttachmentLink
            The download link.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.get_download_link_for_file(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                attachment_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_download_link_for_file)(
            id, attachment_id, request_options=request_options
        )

    def follow_agents_answer(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> AsyncGenerator[str, None]:  # type: ignore[override]
        """
        Streams the agent’s answer as it is written, as server-sent events. Each event is named by its type, and its `data` is JSON carrying the same `type`:

        - `draft` (`text`): the current step’s text so far, sent first when you join mid-answer.
        - `text` (`offset`, `text`): more text; `offset` is where it starts in the current step’s text.
        - `step`: the step’s text is in the thread now (`GET /sessions/{id}`); the next text starts a new step.
        - `reset`: drop the current step’s text; it is written again.
        - `end`: the answer is finished.

        Comment lines (`: heartbeat`) keep the connection open. The stream closes after `end`, at once when the agent is not answering, and after a time limit; then read the session for the result.

        Parameters
        ----------
        id : str
            The session.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.AsyncIterator[str]
            Server-sent events until the answer ends.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            async for chunk in client.sessions.follow_agents_answer(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_generator = super().follow_agents_answer(
            id, request_options=request_options
        )

        async def async_generator():
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_generator, exhausted)
                finally:
                    if closing.is_set():
                        sync_generator.close()

            try:
                while True:
                    item = await asyncio.to_thread(pull)
                    if item is exhausted:
                        return
                    yield item
            finally:
                closing.set()
                try:
                    sync_generator.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return async_generator()

    def send_message(
        self,
        id: str,
        *,
        body: str,
        attachment_ids: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Session]:  # type: ignore[override]
        """
        Adds a message to the thread; the agent starts answering it at once. Follow the answer with `GET /sessions/{id}/live`. Sent while the agent is answering, the message waits in the thread with `status: queued` and the agent answers it as soon as the current answer ends. Refused when the organization’s plan allows no more work.

        Parameters
        ----------
        id : str
            The session.

        body : str
            The message.

        attachment_ids : typing.Optional[typing.Sequence[str]]
            Files uploaded with `POST /sessions/attachments/uploads` that ride on this message.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session, with the message in its thread. `working` is true while the agent answers.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.send_message(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                body="body",
            )


        asyncio.run(main())
        """
        return to_async(super().send_message)(
            id,
            body=body,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"attachment_ids": attachment_ids}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def stop_agent(
        self,
        id: str,
        *,
        turn_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Session]:  # type: ignore[override]
        """
        Stops the answer the agent is writing; a notice in the thread says who stopped it. Messages that waited for it stay in the thread, read with the next message. Does nothing when the agent is not answering. Pass the `turnId` you read: when that answer has ended and a newer one is running, nothing is stopped and the request is refused with `409`. Runs the session started keep going.

        Parameters
        ----------
        id : str
            The session.

        turn_id : typing.Optional[str]
            The answer to stop, the session’s `turnId` as you last read it. When that answer has ended and a newer one is running, nothing is stopped and the request is refused with `409`. Absent stops whatever is running.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Session
            The session as it is now.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.stop_agent(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().stop_agent)(
            id,
            **dict[str, Any](
                {k: v for k, v in {"turn_id": turn_id}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )

    def upload_image_for_message(
        self,
        *,
        file: bytes,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SessionAttachment]:  # type: ignore[override]
        """
        Uploads one PNG, JPEG, WebP or GIF image of up to 3.75 MB, as the `file` field of a multipart form. Send its `id` in the `attachmentIds` of the message it goes with. What the image is is read from its bytes, whatever the request says. For any other file, or a larger one, use `POST /sessions/attachments/uploads`. Refused while you have too many files uploaded and not yet sent.

        Parameters
        ----------
        file : core.File

        organization_id : str
            The organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionAttachment
            The image, ready to send with a message.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.upload_image_for_message(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                file="file",
            )


        asyncio.run(main())
        """
        return to_async(super().upload_image_for_message)(
            file=file, organization_id=organization_id, request_options=request_options
        )

    def finish_uploading_file(
        self,
        attachment_id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SessionAttachment]:  # type: ignore[override]
        """
        Records a file whose bytes were put with the grant from `POST /sessions/attachments/uploads`: its size and type are read from what was stored. Refused when no bytes arrived; start the upload again. Calling it again for a completed file returns the same file.

        Parameters
        ----------
        attachment_id : str
            The file, as its upload returned it.

        organization_id : str
            The organization.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionAttachment
            The file, ready to send with a message.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.finish_uploading_file(
                attachment_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().finish_uploading_file)(
            attachment_id,
            organization_id=organization_id,
            request_options=request_options,
        )

    def start_uploading_file(
        self,
        *,
        organization_id: str,
        name: str,
        bytes: float,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SessionAttachmentUpload]:  # type: ignore[override]
        """
        A file of any type, up to 512 MB, is uploaded in three steps:

        1. Call this with the file’s name and exact size. You get the file’s `id` and an `upload` grant.
        2. `PUT` the bytes to `upload.url` with every header in `upload.headers`, within a few minutes. The bytes go straight to storage, not through this API.
        3. Call `POST /sessions/attachments/{attachmentId}/complete`.

        Then send the `id` in the `attachmentIds` of a message. A file that is never sent is deleted after a while. Refused while you have too many files uploaded and not yet sent.

        Parameters
        ----------
        organization_id : str
            Organization the file is attached in

        name : str
            The file’s own name, shown to members

        bytes : float
            The file’s exact size; the upload must send this many bytes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SessionAttachmentUpload
            The file, at 0 bytes, and where to put its bytes.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.sessions.start_uploading_file(
                organization_id="3065843a-ead4-4cbe-924c-c8ebbaaf55ee",
                name="name",
                bytes=475960395.89,
            )


        asyncio.run(main())
        """
        return to_async(super().start_uploading_file)(
            organization_id=organization_id,
            name=name,
            bytes=bytes,
            request_options=request_options,
        )


class AsyncRawSessionsClient:
    """
    Async raw-response client for AsyncSessionsClient.
    """

    def __init__(self, client: AsyncSessionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_sessions(
        self,
        *,
        organization_id: str,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[float] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[List[SessionSummary]]:
        data = await AsyncSessionsClient.list_sessions(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"cursor": cursor, "limit": limit}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def start_session(
        self,
        *,
        organization_id: str,
        prompt: str,
        target_repos: Optional[List[str]] = SENTINEL,
        capability: Optional[StartFactorySessionDtoCapability] = SENTINEL,
        autonomy: Optional[StartFactorySessionDtoAutonomy] = SENTINEL,
        attachment_ids: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = await AsyncSessionsClient.start_session(
            self._client,
            organization_id=organization_id,
            prompt=prompt,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "capability": capability,
                        "autonomy": autonomy,
                        "attachment_ids": attachment_ids,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_session(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Session]:
        data = await AsyncSessionsClient.get_session(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def change_session(
        self,
        id: str,
        *,
        target_repos: Optional[List[str]] = SENTINEL,
        capability: Optional[UpdateFactorySessionDtoCapability] = SENTINEL,
        autonomy: Optional[UpdateFactorySessionDtoAutonomy] = SENTINEL,
        add_repos: Optional[List[str]] = SENTINEL,
        remove_repos: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = await AsyncSessionsClient.change_session(
            self._client,
            id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "target_repos": target_repos,
                        "capability": capability,
                        "autonomy": autonomy,
                        "add_repos": add_repos,
                        "remove_repos": remove_repos,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_who_sees_session(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[WorkAccess]:
        data = await AsyncSessionsClient.get_who_sees_session(
            self._client, id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def change_who_sees_session(
        self,
        id: str,
        *,
        visibility: Optional[UpdateFactoryWorkAccessDtoVisibility] = SENTINEL,
        org_access: Optional[UpdateFactoryWorkAccessDtoOrgAccess] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkAccess]:
        data = await AsyncSessionsClient.change_who_sees_session(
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

    async def share_session(
        self,
        id: str,
        *,
        grants: List[FactoryWorkGrantDto],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[WorkAccess]:
        data = await AsyncSessionsClient.share_session(
            self._client, id, grants=grants, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def approve_or_decline_proposed_change(
        self,
        id: str,
        event_id: str,
        *,
        decision: DecideFactorySessionApprovalDtoDecision,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = await AsyncSessionsClient.approve_or_decline_proposed_change(
            self._client,
            id,
            event_id,
            decision=decision,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_download_link_for_file(
        self,
        id: str,
        attachment_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionAttachmentLink]:
        data = await AsyncSessionsClient.get_download_link_for_file(
            self._client, id, attachment_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def follow_agents_answer(
        self, id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AsyncGenerator[str, None]]:
        _call_client = self._client._for_one_call()
        data = AsyncSessionsClient.follow_agents_answer(
            _call_client, id, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )

    async def send_message(
        self,
        id: str,
        *,
        body: str,
        attachment_ids: Optional[List[str]] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = await AsyncSessionsClient.send_message(
            self._client,
            id,
            body=body,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"attachment_ids": attachment_ids}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def stop_agent(
        self,
        id: str,
        *,
        turn_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Session]:
        data = await AsyncSessionsClient.stop_agent(
            self._client,
            id,
            **dict[str, Any](
                {k: v for k, v in {"turn_id": turn_id}.items() if v is not SENTINEL}
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def upload_image_for_message(
        self,
        *,
        file: bytes,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionAttachment]:
        data = await AsyncSessionsClient.upload_image_for_message(
            self._client,
            file=file,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def finish_uploading_file(
        self,
        attachment_id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionAttachment]:
        data = await AsyncSessionsClient.finish_uploading_file(
            self._client,
            attachment_id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def start_uploading_file(
        self,
        *,
        organization_id: str,
        name: str,
        bytes: float,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SessionAttachmentUpload]:
        data = await AsyncSessionsClient.start_uploading_file(
            self._client,
            organization_id=organization_id,
            name=name,
            bytes=bytes,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
