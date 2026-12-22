from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import (
    Error,
    FactorySkillContentDto,
    FactorySkillImportDto,
    FactorySkillInstallationDto,
    FactorySkillOrganizationDto,
    Skill,
    SkillMetadata,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import AtlanticEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class SkillsClient(BaseService):
    """
    Fern-style resource client for SkillsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_skills_config: SdkConfig = {}
        self._create_skill_config: SdkConfig = {}
        self._get_skill_config: SdkConfig = {}
        self._install_skill_config: SdkConfig = {}
        self._enable_or_pause_installed_skill_config: SdkConfig = {}
        self._add_version_to_skill_config: SdkConfig = {}
        self._import_skill_md_file_config: SdkConfig = {}

    def set_list_skills_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_skills.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_skills_config = config
        return self

    def set_create_skill_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create_skill.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_skill_config = config
        return self

    def set_get_skill_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_skill.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_skill_config = config
        return self

    def set_install_skill_config(self, config: SdkConfig):
        """
        Sets method-level configuration for install_skill.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._install_skill_config = config
        return self

    def set_enable_or_pause_installed_skill_config(self, config: SdkConfig):
        """
        Sets method-level configuration for enable_or_pause_installed_skill.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._enable_or_pause_installed_skill_config = config
        return self

    def set_add_version_to_skill_config(self, config: SdkConfig):
        """
        Sets method-level configuration for add_version_to_skill.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._add_version_to_skill_config = config
        return self

    def set_import_skill_md_file_config(self, config: SdkConfig):
        """
        Sets method-level configuration for import_skill_md_file.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._import_skill_md_file_config = config
        return self

    @property
    def with_raw_response(self) -> "RawSkillsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawSkillsClient(self)

    @cast_models
    def list_skills(
        self, *, organization_id: str, request_options: Optional[RequestOptions] = None
    ) -> List[Skill]:
        """
        Every skill the organization owns, and every skill published to the marketplace, newest first. `installation` says whether a skill is installed in this organization and enabled.

        Parameters
        ----------
        organization_id : str
            The organization to list skills for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Skill]
            The skills.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.skills.list_skills(
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._list_skills_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/skills",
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
            List[Skill],
            (
                [
                    Skill.model_validate(item)
                    for item in (response if isinstance(response, list) else [])
                ]
                if should_validate_response(resolved_config)
                else construct_lenient(
                    List[Skill], (response if isinstance(response, list) else [])
                )
            ),
        )

    @cast_models
    def create_skill(
        self,
        *,
        content: str,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Skill:
        """
        Creates a private skill from SKILL.md-style content: optional YAML frontmatter (`name`, `description`, `category`, `tags`, `requirements`, `sources`) followed by the instructions. Fields sent in the body win over the frontmatter, and a name is required from one or the other. The skill starts with version 1 as a draft and is installed and enabled in the organization.

        Parameters
        ----------
        content : str
            The skill in SKILL.md form: optional YAML frontmatter between `---`
            lines, then the instructions. 100,000 characters at most.

        organization_id : str
            The organization the skill belongs to or is installed in.

        metadata : typing.Optional[SkillMetadata]

        name : typing.Optional[str]
            The skill's name. Required here or in the frontmatter.

        description : typing.Optional[str]
            What the skill is for.

        category : typing.Optional[str]
            A category to group it under; `Custom` when none is given.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The new skill.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.skills.create_skill(
            metadata={
                "tags": [
                    "tags"
                ],
                "requirements": [
                    "repository"
                ],
                "sources": [
                    {
                        "name": "Writing good commit messages",
                        "url": "https://example.com/guides/commit-messages",
                        "license": "CC-BY-4.0"
                    }
                ]
            },
            content="content",
            organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_skill_config, request_options
        )

        request_body = FactorySkillContentDto(
            content=content,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(FactorySkillContentDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/skills",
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
            Skill,
            (
                None
                if response in (b"", "")
                else (
                    Skill.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Skill, response)
                )
            ),
        )

    @cast_models
    def get_skill(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Skill:
        """
        A skill the organization owns, or one published to the marketplace, with its versions.

        Parameters
        ----------
        id : str
            The skill id.

        organization_id : str
            The organization reading the skill.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The skill.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.skills.get_skill(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
        )
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._get_skill_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/skills/{{id}}",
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
            Skill,
            (
                None
                if response in (b"", "")
                else (
                    Skill.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Skill, response)
                )
            ),
        )

    @cast_models
    def install_skill(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Skill:
        """
        Installs a marketplace skill, or one of the organization’s own, in the organization and enables it. Installing starts no work: the agent uses an enabled skill when the work calls for it. A skill that is already installed is enabled again.

        Parameters
        ----------
        id : str
            The skill id.

        organization_id : str
            The organization the skill belongs to or is installed in.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The installed skill.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.skills.install_skill(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._install_skill_config, request_options
        )

        request_body = FactorySkillOrganizationDto(organization_id=organization_id)
        Validator(FactorySkillOrganizationDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/skills/{{id}}/install",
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
            Skill,
            (
                None
                if response in (b"", "")
                else (
                    Skill.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Skill, response)
                )
            ),
        )

    @cast_models
    def enable_or_pause_installed_skill(
        self,
        id: str,
        *,
        organization_id: str,
        enabled: bool,
        request_options: Optional[RequestOptions] = None,
    ) -> Skill:
        """
        A paused skill stays installed but the agent does not use it until it is enabled again.

        Parameters
        ----------
        id : str
            The skill id.

        organization_id : str
            The organization the skill belongs to or is installed in.

        enabled : bool
            `true` to enable the skill, `false` to pause it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The skill.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.skills.enable_or_pause_installed_skill(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
            enabled=False,
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._enable_or_pause_installed_skill_config, request_options
        )

        request_body = FactorySkillInstallationDto(
            organization_id=organization_id, enabled=enabled
        )
        Validator(FactorySkillInstallationDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/skills/{{id}}/installation",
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
            Skill,
            (
                None
                if response in (b"", "")
                else (
                    Skill.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Skill, response)
                )
            ),
        )

    @cast_models
    def add_version_to_skill(
        self,
        id: str,
        *,
        content: str,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Skill:
        """
        Adds the next version of a skill the organization owns, as a draft. Versions never change once written: to revise a skill, add a version. Anything the body and frontmatter leave out is carried over from the previous version. Your organization’s work uses the newest version right away; other organizations keep using the newest version published to the marketplace.

        Parameters
        ----------
        id : str
            The skill id.

        content : str
            The skill in SKILL.md form: optional YAML frontmatter between `---`
            lines, then the instructions. 100,000 characters at most.

        organization_id : str
            The organization the skill belongs to or is installed in.

        metadata : typing.Optional[SkillMetadata]

        name : typing.Optional[str]
            The skill's name. Required here or in the frontmatter.

        description : typing.Optional[str]
            What the skill is for.

        category : typing.Optional[str]
            A category to group it under; `Custom` when none is given.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The skill, with the new version.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.skills.add_version_to_skill(
            id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            metadata={
                "tags": [
                    "tags"
                ],
                "requirements": [
                    "repository"
                ],
                "sources": [
                    {
                        "name": "Writing good commit messages",
                        "url": "https://example.com/guides/commit-messages",
                        "license": "CC-BY-4.0"
                    }
                ]
            },
            content="content",
            organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
        )
        """

        Validator(str).validate(id, "id")

        resolved_config = self._get_resolved_config(
            self._add_version_to_skill_config, request_options
        )

        request_body = FactorySkillContentDto(
            content=content,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(FactorySkillContentDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/skills/{{id}}/versions",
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
            Skill,
            (
                None
                if response in (b"", "")
                else (
                    Skill.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Skill, response)
                )
            ),
        )

    @cast_models
    def import_skill_md_file(
        self,
        *,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        markdown: Optional[str] = SENTINEL,
        content: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Skill:
        """
        Same as creating a skill, with the file sent as `markdown`. Skills are text only: nothing in the file is run, and a skill never grants the agent a tool or a permission.

        Parameters
        ----------
        organization_id : str
            The organization the skill belongs to or is installed in.

        metadata : typing.Optional[SkillMetadata]

        markdown : typing.Optional[str]
            The SKILL.md file's text. Required unless `content` is sent instead.

        content : typing.Optional[str]
            The same text as `markdown`, under the name `POST /skills` uses.

        name : typing.Optional[str]
            The skill's name. Required here or in the frontmatter.

        description : typing.Optional[str]
            What the skill is for.

        category : typing.Optional[str]
            A category to group it under; `Custom` when none is given.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The new skill.

        Examples
        --------
        from getatlantic import Atlantic

        client = Atlantic(
            api_key="YOUR_API_KEY",
        )
        client.skills.import_skill_md_file(
            metadata={
                "tags": [
                    "tags"
                ],
                "requirements": [
                    "repository"
                ],
                "sources": [
                    {
                        "name": "Writing good commit messages",
                        "url": "https://example.com/guides/commit-messages",
                        "license": "CC-BY-4.0"
                    }
                ]
            },
            organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
        )
        """

        resolved_config = self._get_resolved_config(
            self._import_skill_md_file_config, request_options
        )

        request_body = FactorySkillImportDto(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "markdown": markdown,
                        "content": content,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(FactorySkillImportDto).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or AtlanticEnvironment.DEFAULT.url}/skills/import",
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
            Skill,
            (
                None
                if response in (b"", "")
                else (
                    Skill.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(Skill, response)
                )
            ),
        )


class RawSkillsClient:
    """
    Raw-response client for SkillsClient.

    Each method delegates to the matching :class:`SkillsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: SkillsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_skills(
        self, *, organization_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[Skill]]:
        data = SkillsClient.list_skills(
            self._client,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create_skill(
        self,
        *,
        content: str,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = SkillsClient.create_skill(
            self._client,
            content=content,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_skill(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = SkillsClient.get_skill(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def install_skill(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = SkillsClient.install_skill(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def enable_or_pause_installed_skill(
        self,
        id: str,
        *,
        organization_id: str,
        enabled: bool,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = SkillsClient.enable_or_pause_installed_skill(
            self._client,
            id,
            organization_id=organization_id,
            enabled=enabled,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def add_version_to_skill(
        self,
        id: str,
        *,
        content: str,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = SkillsClient.add_version_to_skill(
            self._client,
            id,
            content=content,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def import_skill_md_file(
        self,
        *,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        markdown: Optional[str] = SENTINEL,
        content: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = SkillsClient.import_skill_md_file(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "markdown": markdown,
                        "content": content,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncSkillsClient(SkillsClient):
    """
    Async wrapper for SkillsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawSkillsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawSkillsClient(self)

    def list_skills(
        self, *, organization_id: str, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[List[Skill]]:  # type: ignore[override]
        """
        Every skill the organization owns, and every skill published to the marketplace, newest first. `installation` says whether a skill is installed in this organization and enabled.

        Parameters
        ----------
        organization_id : str
            The organization to list skills for.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Skill]
            The skills.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.skills.list_skills(
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().list_skills)(
            organization_id=organization_id, request_options=request_options
        )

    def create_skill(
        self,
        *,
        content: str,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Skill]:  # type: ignore[override]
        """
        Creates a private skill from SKILL.md-style content: optional YAML frontmatter (`name`, `description`, `category`, `tags`, `requirements`, `sources`) followed by the instructions. Fields sent in the body win over the frontmatter, and a name is required from one or the other. The skill starts with version 1 as a draft and is installed and enabled in the organization.

        Parameters
        ----------
        content : str
            The skill in SKILL.md form: optional YAML frontmatter between `---`
            lines, then the instructions. 100,000 characters at most.

        organization_id : str
            The organization the skill belongs to or is installed in.

        metadata : typing.Optional[SkillMetadata]

        name : typing.Optional[str]
            The skill's name. Required here or in the frontmatter.

        description : typing.Optional[str]
            What the skill is for.

        category : typing.Optional[str]
            A category to group it under; `Custom` when none is given.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The new skill.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.skills.create_skill(
                metadata={
                    "tags": [
                        "tags"
                    ],
                    "requirements": [
                        "repository"
                    ],
                    "sources": [
                        {
                            "name": "Writing good commit messages",
                            "url": "https://example.com/guides/commit-messages",
                            "license": "CC-BY-4.0"
                        }
                    ]
                },
                content="content",
                organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
            )


        asyncio.run(main())
        """
        return to_async(super().create_skill)(
            content=content,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_skill(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Skill]:  # type: ignore[override]
        """
        A skill the organization owns, or one published to the marketplace, with its versions.

        Parameters
        ----------
        id : str
            The skill id.

        organization_id : str
            The organization reading the skill.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The skill.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.skills.get_skill(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
            )


        asyncio.run(main())
        """
        return to_async(super().get_skill)(
            id, organization_id=organization_id, request_options=request_options
        )

    def install_skill(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Skill]:  # type: ignore[override]
        """
        Installs a marketplace skill, or one of the organization’s own, in the organization and enables it. Installing starts no work: the agent uses an enabled skill when the work calls for it. A skill that is already installed is enabled again.

        Parameters
        ----------
        id : str
            The skill id.

        organization_id : str
            The organization the skill belongs to or is installed in.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The installed skill.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.skills.install_skill(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
            )


        asyncio.run(main())
        """
        return to_async(super().install_skill)(
            id, organization_id=organization_id, request_options=request_options
        )

    def enable_or_pause_installed_skill(
        self,
        id: str,
        *,
        organization_id: str,
        enabled: bool,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Skill]:  # type: ignore[override]
        """
        A paused skill stays installed but the agent does not use it until it is enabled again.

        Parameters
        ----------
        id : str
            The skill id.

        organization_id : str
            The organization the skill belongs to or is installed in.

        enabled : bool
            `true` to enable the skill, `false` to pause it.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The skill.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.skills.enable_or_pause_installed_skill(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
                enabled=False,
            )


        asyncio.run(main())
        """
        return to_async(super().enable_or_pause_installed_skill)(
            id,
            organization_id=organization_id,
            enabled=enabled,
            request_options=request_options,
        )

    def add_version_to_skill(
        self,
        id: str,
        *,
        content: str,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Skill]:  # type: ignore[override]
        """
        Adds the next version of a skill the organization owns, as a draft. Versions never change once written: to revise a skill, add a version. Anything the body and frontmatter leave out is carried over from the previous version. Your organization’s work uses the newest version right away; other organizations keep using the newest version published to the marketplace.

        Parameters
        ----------
        id : str
            The skill id.

        content : str
            The skill in SKILL.md form: optional YAML frontmatter between `---`
            lines, then the instructions. 100,000 characters at most.

        organization_id : str
            The organization the skill belongs to or is installed in.

        metadata : typing.Optional[SkillMetadata]

        name : typing.Optional[str]
            The skill's name. Required here or in the frontmatter.

        description : typing.Optional[str]
            What the skill is for.

        category : typing.Optional[str]
            A category to group it under; `Custom` when none is given.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The skill, with the new version.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.skills.add_version_to_skill(
                id="9e87fed6-5634-4f62-b06c-f71f2c14463f",
                metadata={
                    "tags": [
                        "tags"
                    ],
                    "requirements": [
                        "repository"
                    ],
                    "sources": [
                        {
                            "name": "Writing good commit messages",
                            "url": "https://example.com/guides/commit-messages",
                            "license": "CC-BY-4.0"
                        }
                    ]
                },
                content="content",
                organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
            )


        asyncio.run(main())
        """
        return to_async(super().add_version_to_skill)(
            id,
            content=content,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def import_skill_md_file(
        self,
        *,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        markdown: Optional[str] = SENTINEL,
        content: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Skill]:  # type: ignore[override]
        """
        Same as creating a skill, with the file sent as `markdown`. Skills are text only: nothing in the file is run, and a skill never grants the agent a tool or a permission.

        Parameters
        ----------
        organization_id : str
            The organization the skill belongs to or is installed in.

        metadata : typing.Optional[SkillMetadata]

        markdown : typing.Optional[str]
            The SKILL.md file's text. Required unless `content` is sent instead.

        content : typing.Optional[str]
            The same text as `markdown`, under the name `POST /skills` uses.

        name : typing.Optional[str]
            The skill's name. Required here or in the frontmatter.

        description : typing.Optional[str]
            What the skill is for.

        category : typing.Optional[str]
            A category to group it under; `Custom` when none is given.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Skill
            The new skill.

        Examples
        --------
        import asyncio

        from getatlantic import AsyncAtlantic

        client = AsyncAtlantic(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.skills.import_skill_md_file(
                metadata={
                    "tags": [
                        "tags"
                    ],
                    "requirements": [
                        "repository"
                    ],
                    "sources": [
                        {
                            "name": "Writing good commit messages",
                            "url": "https://example.com/guides/commit-messages",
                            "license": "CC-BY-4.0"
                        }
                    ]
                },
                organization_id="78805e1a-c00c-4051-bc3c-0a93c4a3b2c5",
            )


        asyncio.run(main())
        """
        return to_async(super().import_skill_md_file)(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "markdown": markdown,
                        "content": content,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawSkillsClient:
    """
    Async raw-response client for AsyncSkillsClient.
    """

    def __init__(self, client: AsyncSkillsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_skills(
        self, *, organization_id: str, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[List[Skill]]:
        data = await AsyncSkillsClient.list_skills(
            self._client,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create_skill(
        self,
        *,
        content: str,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = await AsyncSkillsClient.create_skill(
            self._client,
            content=content,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_skill(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = await AsyncSkillsClient.get_skill(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def install_skill(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = await AsyncSkillsClient.install_skill(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def enable_or_pause_installed_skill(
        self,
        id: str,
        *,
        organization_id: str,
        enabled: bool,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = await AsyncSkillsClient.enable_or_pause_installed_skill(
            self._client,
            id,
            organization_id=organization_id,
            enabled=enabled,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def add_version_to_skill(
        self,
        id: str,
        *,
        content: str,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = await AsyncSkillsClient.add_version_to_skill(
            self._client,
            id,
            content=content,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def import_skill_md_file(
        self,
        *,
        organization_id: str,
        metadata: Optional[SkillMetadata] = SENTINEL,
        markdown: Optional[str] = SENTINEL,
        content: Optional[str] = SENTINEL,
        name: Optional[str] = SENTINEL,
        description: Optional[str] = SENTINEL,
        category: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Skill]:
        data = await AsyncSkillsClient.import_skill_md_file(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "metadata": metadata,
                        "markdown": markdown,
                        "content": content,
                        "name": name,
                        "description": description,
                        "category": category,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
