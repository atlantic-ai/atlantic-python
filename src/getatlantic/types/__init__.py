"""Lazy model exports.

Names are resolved on first attribute access via PEP 562 ``__getattr__``,
then cached in module globals. Avoids the multi-second eager-import cost
on SDKs with thousands of generated models.
"""

import importlib
import threading
import typing

import pydantic

from .utils import base_model as _base_model

if typing.TYPE_CHECKING:
    from .run_list_item import (
        RunListItem as RunListItem,
        RunListItemStatus as RunListItemStatus,
        RunListItemPrOutcome as RunListItemPrOutcome,
        RunListItemQaVerdict as RunListItemQaVerdict,
        RunListItemVisibility as RunListItemVisibility,
        RunListItemOrgAccess as RunListItemOrgAccess,
    )
    from .start_run_dto import (
        StartRunDto as StartRunDto,
        StartRunDtoCapability as StartRunDtoCapability,
    )
    from .run import (
        Run as Run,
        RunStatus as RunStatus,
        RunCapability as RunCapability,
        RunPrOutcome as RunPrOutcome,
        RunPreviewStatus as RunPreviewStatus,
        RunQaVerdict as RunQaVerdict,
        QaCoverageVerdict as QaCoverageVerdict,
        RunMobileQaVerdict as RunMobileQaVerdict,
        RunVisibility as RunVisibility,
        RunOrgAccess as RunOrgAccess,
    )
    from .run_detail import (
        RunDetail as RunDetail,
        RunDetailStatus as RunDetailStatus,
        RunDetailCapability as RunDetailCapability,
        RunDetailPrOutcome as RunDetailPrOutcome,
        RunDetailPreviewStatus as RunDetailPreviewStatus,
        RunDetailQaVerdict as RunDetailQaVerdict,
        RunDetailQaCoverageVerdict as RunDetailQaCoverageVerdict,
        RunDetailMobileQaVerdict as RunDetailMobileQaVerdict,
        RunDetailVisibility as RunDetailVisibility,
        RunDetailOrgAccess as RunDetailOrgAccess,
    )
    from .work_access import (
        WorkAccess as WorkAccess,
        WorkAccessVisibility as WorkAccessVisibility,
        WorkAccessOrgAccess as WorkAccessOrgAccess,
    )
    from .update_factory_work_access_dto import (
        UpdateFactoryWorkAccessDto as UpdateFactoryWorkAccessDto,
        UpdateFactoryWorkAccessDtoVisibility as UpdateFactoryWorkAccessDtoVisibility,
        UpdateFactoryWorkAccessDtoOrgAccess as UpdateFactoryWorkAccessDtoOrgAccess,
    )
    from .replace_factory_work_grants_dto import (
        ReplaceFactoryWorkGrantsDto as ReplaceFactoryWorkGrantsDto,
    )
    from .run_file_diff import RunFileDiff as RunFileDiff
    from .preview_access import PreviewAccess as PreviewAccess
    from .preview_share import PreviewShare as PreviewShare
    from .preview_share_revoked import PreviewShareRevoked as PreviewShareRevoked
    from .run_qa_coverage import RunQaCoverage as RunQaCoverage, Verdict as Verdict
    from .submit_qa_login_dto import SubmitQaLoginDto as SubmitQaLoginDto
    from .qa_login_receipt import QaLoginReceipt as QaLoginReceipt
    from .run_recordings import RunRecordings as RunRecordings
    from .request_fixes_dto import RequestFixesDto as RequestFixesDto
    from .rerun_run_dto import (
        RerunRunDto as RerunRunDto,
        RerunRunDtoCapability as RerunRunDtoCapability,
    )
    from .run_timeline_event import RunTimelineEvent as RunTimelineEvent
    from .run_counts import RunCounts as RunCounts
    from .session_summary import (
        SessionSummary as SessionSummary,
        SessionSummaryVisibility as SessionSummaryVisibility,
        SessionSummaryOrgAccess as SessionSummaryOrgAccess,
        SessionSummaryCapability as SessionSummaryCapability,
        SessionSummaryAutonomy as SessionSummaryAutonomy,
    )
    from .start_factory_session_dto import (
        StartFactorySessionDto as StartFactorySessionDto,
        StartFactorySessionDtoCapability as StartFactorySessionDtoCapability,
        StartFactorySessionDtoAutonomy as StartFactorySessionDtoAutonomy,
    )
    from .session import (
        Session as Session,
        SessionVisibility as SessionVisibility,
        SessionOrgAccess as SessionOrgAccess,
        SessionCapability as SessionCapability,
        SessionAutonomy as SessionAutonomy,
    )
    from .update_factory_session_dto import (
        UpdateFactorySessionDto as UpdateFactorySessionDto,
        UpdateFactorySessionDtoCapability as UpdateFactorySessionDtoCapability,
        UpdateFactorySessionDtoAutonomy as UpdateFactorySessionDtoAutonomy,
    )
    from .decide_factory_session_approval_dto import (
        DecideFactorySessionApprovalDto as DecideFactorySessionApprovalDto,
        DecideFactorySessionApprovalDtoDecision as DecideFactorySessionApprovalDtoDecision,
    )
    from .session_attachment_link import SessionAttachmentLink as SessionAttachmentLink
    from .send_factory_session_message_dto import (
        SendFactorySessionMessageDto as SendFactorySessionMessageDto,
    )
    from .stop_factory_session_dto import StopFactorySessionDto as StopFactorySessionDto
    from .upload_image_for_message_request import (
        UploadImageForMessageRequest as UploadImageForMessageRequest,
    )
    from .session_attachment import SessionAttachment as SessionAttachment
    from .begin_factory_session_attachment_dto import (
        BeginFactorySessionAttachmentDto as BeginFactorySessionAttachmentDto,
    )
    from .session_attachment_upload import (
        SessionAttachmentUpload as SessionAttachmentUpload,
    )
    from .rule import Rule as Rule, RuleCapability as RuleCapability
    from .create_factory_rule_dto import (
        CreateFactoryRuleDto as CreateFactoryRuleDto,
        CreateFactoryRuleDtoCapability as CreateFactoryRuleDtoCapability,
    )
    from .update_factory_rule_dto import (
        UpdateFactoryRuleDto as UpdateFactoryRuleDto,
        UpdateFactoryRuleDtoCapability as UpdateFactoryRuleDtoCapability,
    )
    from .deleted_rule import DeletedRule as DeletedRule
    from .skill import Skill as Skill, SkillVisibility as SkillVisibility
    from .factory_skill_content_dto import (
        FactorySkillContentDto as FactorySkillContentDto,
    )
    from .factory_skill_organization_dto import (
        FactorySkillOrganizationDto as FactorySkillOrganizationDto,
    )
    from .factory_skill_installation_dto import (
        FactorySkillInstallationDto as FactorySkillInstallationDto,
    )
    from .factory_skill_import_dto import FactorySkillImportDto as FactorySkillImportDto
    from .wiki_entry_list import WikiEntryList as WikiEntryList
    from .list_wiki_entries_request_sort import (
        ListWikiEntriesRequestSort as ListWikiEntriesRequestSort,
    )
    from .list_wiki_entries_request_direction import (
        ListWikiEntriesRequestDirection as ListWikiEntriesRequestDirection,
    )
    from .list_wiki_entries_request_scope import (
        ListWikiEntriesRequestScope as ListWikiEntriesRequestScope,
    )
    from .list_wiki_entries_request_kind import (
        ListWikiEntriesRequestKind as ListWikiEntriesRequestKind,
    )
    from .list_wiki_entries_request_source import (
        ListWikiEntriesRequestSource as ListWikiEntriesRequestSource,
    )
    from .list_wiki_entries_request_status import (
        ListWikiEntriesRequestStatus as ListWikiEntriesRequestStatus,
    )
    from .wiki_entry_detail import (
        WikiEntryDetail as WikiEntryDetail,
        WikiEntryDetailKind as WikiEntryDetailKind,
        WikiEntryDetailStatus as WikiEntryDetailStatus,
        WikiEntryDetailScope as WikiEntryDetailScope,
        WikiEntryDetailSource as WikiEntryDetailSource,
        WikiEntryDetailSourcesItem as WikiEntryDetailSourcesItem,
    )
    from .delete_factory_wiki_dto import (
        DeleteFactoryWikiDto as DeleteFactoryWikiDto,
        DeleteFactoryWikiDtoConfirmation as DeleteFactoryWikiDtoConfirmation,
    )
    from .wiki_entry_deleted import WikiEntryDeleted as WikiEntryDeleted
    from .correct_factory_wiki_dto import CorrectFactoryWikiDto as CorrectFactoryWikiDto
    from .deactivate_factory_wiki_dto import (
        DeactivateFactoryWikiDto as DeactivateFactoryWikiDto,
    )
    from .promote_factory_wiki_dto import PromoteFactoryWikiDto as PromoteFactoryWikiDto
    from .repository_wiki_list import RepositoryWikiList as RepositoryWikiList
    from .repository_wiki import (
        RepositoryWiki as RepositoryWiki,
        RepositoryWikiStatus as RepositoryWikiStatus,
    )
    from .generate_factory_deep_wiki_dto import (
        GenerateFactoryDeepWikiDto as GenerateFactoryDeepWikiDto,
    )
    from .repository_wiki_generation import (
        RepositoryWikiGeneration as RepositoryWikiGeneration,
    )
    from .organization import Organization as Organization
    from .repository_access import RepositoryAccess as RepositoryAccess
    from .health import Health as Health
    from .run_pull_request import (
        RunPullRequest as RunPullRequest,
        RunPullRequestOutcome as RunPullRequestOutcome,
    )
    from .start_run_task_dto import StartRunTaskDto as StartRunTaskDto
    from .run_trigger import RunTrigger as RunTrigger
    from .run_remedy import RunRemedy as RunRemedy, RunRemedyOwner as RunRemedyOwner
    from .run_pushed_branch import RunPushedBranch as RunPushedBranch
    from .work_access_grant import (
        WorkAccessGrant as WorkAccessGrant,
        WorkAccessGrantPrincipalType as WorkAccessGrantPrincipalType,
        WorkAccessGrantAccess as WorkAccessGrantAccess,
    )
    from .factory_work_grant_dto import (
        FactoryWorkGrantDto as FactoryWorkGrantDto,
        FactoryWorkGrantDtoPrincipalType as FactoryWorkGrantDtoPrincipalType,
        FactoryWorkGrantDtoAccess as FactoryWorkGrantDtoAccess,
    )
    from .run_diff_hunk import RunDiffHunk as RunDiffHunk
    from .run_qa_scenario import (
        RunQaScenario as RunQaScenario,
        RunQaScenarioSuite as RunQaScenarioSuite,
        RunQaScenarioStatus as RunQaScenarioStatus,
        RunQaScenarioErrorClass as RunQaScenarioErrorClass,
    )
    from .run_qa_evidence import RunQaEvidence as RunQaEvidence
    from .run_recording import (
        RunRecording as RunRecording,
        RunRecordingKind as RunRecordingKind,
        RunRecordingSurface as RunRecordingSurface,
        RunRecordingPlatform as RunRecordingPlatform,
    )
    from .session_event import (
        SessionEvent as SessionEvent,
        SessionEventKind as SessionEventKind,
        SessionEventStatus as SessionEventStatus,
    )
    from .session_run import (
        SessionRun as SessionRun,
        SessionRunStatus as SessionRunStatus,
        SessionRunPrOutcome as SessionRunPrOutcome,
        SessionRunQaVerdict as SessionRunQaVerdict,
    )
    from .session_pull_request import SessionPullRequest as SessionPullRequest
    from .session_machine_status import (
        SessionMachineStatus as SessionMachineStatus,
        SessionMachineStatusState as SessionMachineStatusState,
    )
    from .session_upload_grant import SessionUploadGrant as SessionUploadGrant
    from .rule_conditions import RuleConditions as RuleConditions
    from .factory_rule_conditions_dto import (
        FactoryRuleConditionsDto as FactoryRuleConditionsDto,
    )
    from .skill_metadata import (
        SkillMetadata as SkillMetadata,
        SkillMetadataRequirementsItem as SkillMetadataRequirementsItem,
    )
    from .skill_version import (
        SkillVersion as SkillVersion,
        SkillVersionStatus as SkillVersionStatus,
    )
    from .skill_installation import SkillInstallation as SkillInstallation
    from .skill_source import (
        SkillSource as SkillSource,
        SkillSourceKind as SkillSourceKind,
    )
    from .wiki_entry import (
        WikiEntry as WikiEntry,
        WikiEntryKind as WikiEntryKind,
        WikiEntryStatus as WikiEntryStatus,
        WikiEntryScope as WikiEntryScope,
        WikiEntrySource as WikiEntrySource,
        WikiEntrySourcesItem as WikiEntrySourcesItem,
    )
    from .wiki_entry_version import (
        WikiEntryVersion as WikiEntryVersion,
        WikiEntryVersionStatus as WikiEntryVersionStatus,
        WikiEntryVersionRelation as WikiEntryVersionRelation,
    )
    from .wiki_entry_receipt import (
        WikiEntryReceipt as WikiEntryReceipt,
        WikiEntryReceiptSource as WikiEntryReceiptSource,
    )
    from .wiki_entry_application import WikiEntryApplication as WikiEntryApplication
    from .wiki_pagination import WikiPagination as WikiPagination
    from .wiki_actor import WikiActor as WikiActor, WikiActorType as WikiActorType
    from .wiki_receipt_evidence import (
        WikiReceiptEvidence as WikiReceiptEvidence,
        WikiReceiptEvidenceRelation as WikiReceiptEvidenceRelation,
    )
    from .repository_wiki_list_item import (
        RepositoryWikiListItem as RepositoryWikiListItem,
        RepositoryWikiListItemStatus as RepositoryWikiListItemStatus,
        RepositoryWikiListItemJobStatus as RepositoryWikiListItemJobStatus,
    )
    from .repository_profile import RepositoryProfile as RepositoryProfile
    from .repository_wiki_job import (
        RepositoryWikiJob as RepositoryWikiJob,
        RepositoryWikiJobStatus as RepositoryWikiJobStatus,
    )
    from .repository_wiki_version import RepositoryWikiVersion as RepositoryWikiVersion
    from .repository_wiki_page import RepositoryWikiPage as RepositoryWikiPage
    from .repository_wiki_citation import (
        RepositoryWikiCitation as RepositoryWikiCitation,
    )
    from .repository_wiki_state import (
        RepositoryWikiState as RepositoryWikiState,
        RepositoryWikiStateStatus as RepositoryWikiStateStatus,
    )
    from .github_account import GithubAccount as GithubAccount
    from .github_installation import GithubInstallation as GithubInstallation
    from .error import (
        Error as Error,
        ErrorMessage as ErrorMessage,
        ErrorData as ErrorData,
    )


# Names a model annotation can mention besides a model class. Pydantic re-evaluates an INHERITED
# annotation that needs a forward ref in the SUBCLASS's module, not the base's, so a fernMode
# `<Union>_<Variant>` subclass of a model declaring ``children: List[AstNodeInput]`` looks for
# ``List`` in the union's module -- which has no reason to import it. Supplying them through the
# rebuild namespace covers every such name at once. Module globals are layered on top, so a schema
# that happens to be named ``Field`` still wins.
_BUILTIN_NAMESPACE = {
    "typing": typing,
    "Annotated": typing.Annotated,
    "Any": typing.Any,
    "Dict": typing.Dict,
    "List": typing.List,
    "Literal": typing.Literal,
    "Optional": typing.Optional,
    "Union": typing.Union,
    "Field": pydantic.Field,
    "TypeAdapter": pydantic.TypeAdapter,
    "UniqueItems": _base_model.UniqueItems,
}

_MODEL_TO_MODULE = {
    "RunListItem": "run_list_item",
    "RunListItemStatus": "run_list_item",
    "RunListItemPrOutcome": "run_list_item",
    "RunListItemQaVerdict": "run_list_item",
    "RunListItemVisibility": "run_list_item",
    "RunListItemOrgAccess": "run_list_item",
    "StartRunDto": "start_run_dto",
    "StartRunDtoCapability": "start_run_dto",
    "Run": "run",
    "RunStatus": "run",
    "RunCapability": "run",
    "RunPrOutcome": "run",
    "RunPreviewStatus": "run",
    "RunQaVerdict": "run",
    "QaCoverageVerdict": "run",
    "RunMobileQaVerdict": "run",
    "RunVisibility": "run",
    "RunOrgAccess": "run",
    "RunDetail": "run_detail",
    "RunDetailStatus": "run_detail",
    "RunDetailCapability": "run_detail",
    "RunDetailPrOutcome": "run_detail",
    "RunDetailPreviewStatus": "run_detail",
    "RunDetailQaVerdict": "run_detail",
    "RunDetailQaCoverageVerdict": "run_detail",
    "RunDetailMobileQaVerdict": "run_detail",
    "RunDetailVisibility": "run_detail",
    "RunDetailOrgAccess": "run_detail",
    "WorkAccess": "work_access",
    "WorkAccessVisibility": "work_access",
    "WorkAccessOrgAccess": "work_access",
    "UpdateFactoryWorkAccessDto": "update_factory_work_access_dto",
    "UpdateFactoryWorkAccessDtoVisibility": "update_factory_work_access_dto",
    "UpdateFactoryWorkAccessDtoOrgAccess": "update_factory_work_access_dto",
    "ReplaceFactoryWorkGrantsDto": "replace_factory_work_grants_dto",
    "RunFileDiff": "run_file_diff",
    "PreviewAccess": "preview_access",
    "PreviewShare": "preview_share",
    "PreviewShareRevoked": "preview_share_revoked",
    "RunQaCoverage": "run_qa_coverage",
    "Verdict": "run_qa_coverage",
    "SubmitQaLoginDto": "submit_qa_login_dto",
    "QaLoginReceipt": "qa_login_receipt",
    "RunRecordings": "run_recordings",
    "RequestFixesDto": "request_fixes_dto",
    "RerunRunDto": "rerun_run_dto",
    "RerunRunDtoCapability": "rerun_run_dto",
    "RunTimelineEvent": "run_timeline_event",
    "RunCounts": "run_counts",
    "SessionSummary": "session_summary",
    "SessionSummaryVisibility": "session_summary",
    "SessionSummaryOrgAccess": "session_summary",
    "SessionSummaryCapability": "session_summary",
    "SessionSummaryAutonomy": "session_summary",
    "StartFactorySessionDto": "start_factory_session_dto",
    "StartFactorySessionDtoCapability": "start_factory_session_dto",
    "StartFactorySessionDtoAutonomy": "start_factory_session_dto",
    "Session": "session",
    "SessionVisibility": "session",
    "SessionOrgAccess": "session",
    "SessionCapability": "session",
    "SessionAutonomy": "session",
    "UpdateFactorySessionDto": "update_factory_session_dto",
    "UpdateFactorySessionDtoCapability": "update_factory_session_dto",
    "UpdateFactorySessionDtoAutonomy": "update_factory_session_dto",
    "DecideFactorySessionApprovalDto": "decide_factory_session_approval_dto",
    "DecideFactorySessionApprovalDtoDecision": "decide_factory_session_approval_dto",
    "SessionAttachmentLink": "session_attachment_link",
    "SendFactorySessionMessageDto": "send_factory_session_message_dto",
    "StopFactorySessionDto": "stop_factory_session_dto",
    "UploadImageForMessageRequest": "upload_image_for_message_request",
    "SessionAttachment": "session_attachment",
    "BeginFactorySessionAttachmentDto": "begin_factory_session_attachment_dto",
    "SessionAttachmentUpload": "session_attachment_upload",
    "Rule": "rule",
    "RuleCapability": "rule",
    "CreateFactoryRuleDto": "create_factory_rule_dto",
    "CreateFactoryRuleDtoCapability": "create_factory_rule_dto",
    "UpdateFactoryRuleDto": "update_factory_rule_dto",
    "UpdateFactoryRuleDtoCapability": "update_factory_rule_dto",
    "DeletedRule": "deleted_rule",
    "Skill": "skill",
    "SkillVisibility": "skill",
    "FactorySkillContentDto": "factory_skill_content_dto",
    "FactorySkillOrganizationDto": "factory_skill_organization_dto",
    "FactorySkillInstallationDto": "factory_skill_installation_dto",
    "FactorySkillImportDto": "factory_skill_import_dto",
    "WikiEntryList": "wiki_entry_list",
    "ListWikiEntriesRequestSort": "list_wiki_entries_request_sort",
    "ListWikiEntriesRequestDirection": "list_wiki_entries_request_direction",
    "ListWikiEntriesRequestScope": "list_wiki_entries_request_scope",
    "ListWikiEntriesRequestKind": "list_wiki_entries_request_kind",
    "ListWikiEntriesRequestSource": "list_wiki_entries_request_source",
    "ListWikiEntriesRequestStatus": "list_wiki_entries_request_status",
    "WikiEntryDetail": "wiki_entry_detail",
    "WikiEntryDetailKind": "wiki_entry_detail",
    "WikiEntryDetailStatus": "wiki_entry_detail",
    "WikiEntryDetailScope": "wiki_entry_detail",
    "WikiEntryDetailSource": "wiki_entry_detail",
    "WikiEntryDetailSourcesItem": "wiki_entry_detail",
    "DeleteFactoryWikiDto": "delete_factory_wiki_dto",
    "DeleteFactoryWikiDtoConfirmation": "delete_factory_wiki_dto",
    "WikiEntryDeleted": "wiki_entry_deleted",
    "CorrectFactoryWikiDto": "correct_factory_wiki_dto",
    "DeactivateFactoryWikiDto": "deactivate_factory_wiki_dto",
    "PromoteFactoryWikiDto": "promote_factory_wiki_dto",
    "RepositoryWikiList": "repository_wiki_list",
    "RepositoryWiki": "repository_wiki",
    "RepositoryWikiStatus": "repository_wiki",
    "GenerateFactoryDeepWikiDto": "generate_factory_deep_wiki_dto",
    "RepositoryWikiGeneration": "repository_wiki_generation",
    "Organization": "organization",
    "RepositoryAccess": "repository_access",
    "Health": "health",
    "RunPullRequest": "run_pull_request",
    "RunPullRequestOutcome": "run_pull_request",
    "StartRunTaskDto": "start_run_task_dto",
    "RunTrigger": "run_trigger",
    "RunRemedy": "run_remedy",
    "RunRemedyOwner": "run_remedy",
    "RunPushedBranch": "run_pushed_branch",
    "WorkAccessGrant": "work_access_grant",
    "WorkAccessGrantPrincipalType": "work_access_grant",
    "WorkAccessGrantAccess": "work_access_grant",
    "FactoryWorkGrantDto": "factory_work_grant_dto",
    "FactoryWorkGrantDtoPrincipalType": "factory_work_grant_dto",
    "FactoryWorkGrantDtoAccess": "factory_work_grant_dto",
    "RunDiffHunk": "run_diff_hunk",
    "RunQaScenario": "run_qa_scenario",
    "RunQaScenarioSuite": "run_qa_scenario",
    "RunQaScenarioStatus": "run_qa_scenario",
    "RunQaScenarioErrorClass": "run_qa_scenario",
    "RunQaEvidence": "run_qa_evidence",
    "RunRecording": "run_recording",
    "RunRecordingKind": "run_recording",
    "RunRecordingSurface": "run_recording",
    "RunRecordingPlatform": "run_recording",
    "SessionEvent": "session_event",
    "SessionEventKind": "session_event",
    "SessionEventStatus": "session_event",
    "SessionRun": "session_run",
    "SessionRunStatus": "session_run",
    "SessionRunPrOutcome": "session_run",
    "SessionRunQaVerdict": "session_run",
    "SessionPullRequest": "session_pull_request",
    "SessionMachineStatus": "session_machine_status",
    "SessionMachineStatusState": "session_machine_status",
    "SessionUploadGrant": "session_upload_grant",
    "RuleConditions": "rule_conditions",
    "FactoryRuleConditionsDto": "factory_rule_conditions_dto",
    "SkillMetadata": "skill_metadata",
    "SkillMetadataRequirementsItem": "skill_metadata",
    "SkillVersion": "skill_version",
    "SkillVersionStatus": "skill_version",
    "SkillInstallation": "skill_installation",
    "SkillSource": "skill_source",
    "SkillSourceKind": "skill_source",
    "WikiEntry": "wiki_entry",
    "WikiEntryKind": "wiki_entry",
    "WikiEntryStatus": "wiki_entry",
    "WikiEntryScope": "wiki_entry",
    "WikiEntrySource": "wiki_entry",
    "WikiEntrySourcesItem": "wiki_entry",
    "WikiEntryVersion": "wiki_entry_version",
    "WikiEntryVersionStatus": "wiki_entry_version",
    "WikiEntryVersionRelation": "wiki_entry_version",
    "WikiEntryReceipt": "wiki_entry_receipt",
    "WikiEntryReceiptSource": "wiki_entry_receipt",
    "WikiEntryApplication": "wiki_entry_application",
    "WikiPagination": "wiki_pagination",
    "WikiActor": "wiki_actor",
    "WikiActorType": "wiki_actor",
    "WikiReceiptEvidence": "wiki_receipt_evidence",
    "WikiReceiptEvidenceRelation": "wiki_receipt_evidence",
    "RepositoryWikiListItem": "repository_wiki_list_item",
    "RepositoryWikiListItemStatus": "repository_wiki_list_item",
    "RepositoryWikiListItemJobStatus": "repository_wiki_list_item",
    "RepositoryProfile": "repository_profile",
    "RepositoryWikiJob": "repository_wiki_job",
    "RepositoryWikiJobStatus": "repository_wiki_job",
    "RepositoryWikiVersion": "repository_wiki_version",
    "RepositoryWikiPage": "repository_wiki_page",
    "RepositoryWikiCitation": "repository_wiki_citation",
    "RepositoryWikiState": "repository_wiki_state",
    "RepositoryWikiStateStatus": "repository_wiki_state",
    "GithubAccount": "github_account",
    "GithubInstallation": "github_installation",
    "Error": "error",
    "ErrorMessage": "error",
    "ErrorData": "error",
}

_REBUILD_NAMES = frozenset(
    {
        "RunListItem",
        "StartRunDto",
        "Run",
        "RunDetail",
        "WorkAccess",
        "UpdateFactoryWorkAccessDto",
        "ReplaceFactoryWorkGrantsDto",
        "RunFileDiff",
        "PreviewAccess",
        "PreviewShare",
        "PreviewShareRevoked",
        "RunQaCoverage",
        "SubmitQaLoginDto",
        "QaLoginReceipt",
        "RunRecordings",
        "RequestFixesDto",
        "RerunRunDto",
        "RunTimelineEvent",
        "RunCounts",
        "SessionSummary",
        "StartFactorySessionDto",
        "Session",
        "UpdateFactorySessionDto",
        "DecideFactorySessionApprovalDto",
        "SessionAttachmentLink",
        "SendFactorySessionMessageDto",
        "StopFactorySessionDto",
        "UploadImageForMessageRequest",
        "SessionAttachment",
        "BeginFactorySessionAttachmentDto",
        "SessionAttachmentUpload",
        "Rule",
        "CreateFactoryRuleDto",
        "UpdateFactoryRuleDto",
        "DeletedRule",
        "Skill",
        "FactorySkillContentDto",
        "FactorySkillOrganizationDto",
        "FactorySkillInstallationDto",
        "FactorySkillImportDto",
        "WikiEntryList",
        "WikiEntryDetail",
        "DeleteFactoryWikiDto",
        "WikiEntryDeleted",
        "CorrectFactoryWikiDto",
        "DeactivateFactoryWikiDto",
        "PromoteFactoryWikiDto",
        "RepositoryWikiList",
        "RepositoryWiki",
        "GenerateFactoryDeepWikiDto",
        "RepositoryWikiGeneration",
        "Organization",
        "RepositoryAccess",
        "Health",
        "RunPullRequest",
        "StartRunTaskDto",
        "RunTrigger",
        "RunRemedy",
        "RunPushedBranch",
        "WorkAccessGrant",
        "FactoryWorkGrantDto",
        "RunDiffHunk",
        "RunQaScenario",
        "RunQaEvidence",
        "RunRecording",
        "SessionEvent",
        "SessionRun",
        "SessionPullRequest",
        "SessionMachineStatus",
        "SessionUploadGrant",
        "RuleConditions",
        "FactoryRuleConditionsDto",
        "SkillMetadata",
        "SkillVersion",
        "SkillInstallation",
        "SkillSource",
        "WikiEntry",
        "WikiEntryVersion",
        "WikiEntryReceipt",
        "WikiEntryApplication",
        "WikiPagination",
        "WikiActor",
        "WikiReceiptEvidence",
        "RepositoryWikiListItem",
        "RepositoryProfile",
        "RepositoryWikiJob",
        "RepositoryWikiVersion",
        "RepositoryWikiPage",
        "RepositoryWikiCitation",
        "RepositoryWikiState",
        "GithubAccount",
        "GithubInstallation",
    }
)

_INTERNAL_NAMES = frozenset(
    {
        "ErrorData",
    }
)

__all__ = [name for name in _MODEL_TO_MODULE if name not in _INTERNAL_NAMES]

_rebuilt = False


class _CompletionState(threading.local):
    def __init__(self):
        self.pending = []
        self.running = False


_completion = _CompletionState()
_unsettled = []


def _load(name):
    module = _MODEL_TO_MODULE.get(name)
    if module is None:
        return None
    obj = getattr(importlib.import_module("." + module, __name__), name)
    globals()[name] = obj
    return obj


def _rebuild(cls, ns):
    """Rebuild ``cls``, loading on demand whatever its forward refs still need.

    A deferred model can forward-reference a name that is not itself a
    BaseModel — a module-level ``Union`` alias is the common case — and
    no amount of rebuilding the BaseModels brings that alias into ``ns``.
    Pydantic names the one it is missing, so load exactly that and retry
    rather than eagerly importing every model, which is the cost this
    module exists to avoid.

    ``PydanticUndefinedAnnotation`` carries ``.name``; the ``name in ns``
    guard is what terminates the loop, since ``_load`` either adds the
    name or there is nothing more to try. The bound on the iteration count
    is a second belt: it holds even if a future pydantic reports a name
    that never equals the key inserted for it, which would otherwise hang
    an SDK rather than fail it.
    """
    for _ in range(len(_MODEL_TO_MODULE) + 1):
        try:
            # _types_namespace is mandatory: pydantic resolves forward refs
            # against caller-frame locals by default, but we're calling from
            # inside a helper — the names live in this module's globals.
            cls.model_rebuild(_types_namespace=ns)
            return
        except pydantic.PydanticUndefinedAnnotation as missing:
            name = missing.name
            if name in ns:
                return
            try:
                obj = _load(name)
            except Exception:
                return
            if obj is None:
                return
            ns[name] = obj
        except Exception:
            return


def _ensure_rebuilt():
    """Resolve forward refs across every BaseModel in one batched pass.

    Individual model files import their cross-references inside a
    ``TYPE_CHECKING`` block, so at runtime each file's globals contain
    only itself. ``model_rebuild()`` walks the call stack to find
    forward-ref names — calling it from this module once every
    BaseModel has been loaded into our globals is what lets pydantic
    resolve circular refs (the same shape the prior eager-import form
    relied on). Enums, Union types, and error models stay lazy until a
    rebuild asks for one.
    """
    global _rebuilt
    if _rebuilt:
        return
    _rebuilt = True
    for name in _REBUILD_NAMES:
        if name not in globals():
            try:
                _load(name)
            except Exception:
                pass
    ns = dict(_BUILTIN_NAMESPACE)
    ns.update(globals())
    for name in _REBUILD_NAMES:
        cls = globals().get(name)
        if cls is None:
            continue
        _rebuild(cls, ns)


def _complete_models(*classes):
    """Finish the models of an import cycle, called from the bottom of each model's own file.

    A model in a cycle defers its partners to ``TYPE_CHECKING``, so imported by its own submodule
    path it is left half-built and the first ``model_validate`` raises "not fully defined". This
    loads the partners its references name, through ``_rebuild``, and rebuilds every class the
    files it pulled in handed over, so one cycle completes without loading the rest of the package.
    A file imported while a completion is running on the same thread only queues its classes; the
    outermost call settles them all. Each thread completes what it imported itself, so no thread
    waits on another while holding a module's import lock. A class that could not finish yet,
    because a union alias it names was still mid-import, is kept and retried by the next outermost
    call.
    """
    pending = _completion.pending
    pending.extend(classes)
    if _completion.running:
        return
    _completion.running = True
    try:
        ns = dict(_BUILTIN_NAMESPACE)
        ns.update(globals())
        while _unsettled:
            try:
                pending.append(_unsettled.pop())
            except IndexError:
                break
        while pending:
            settled = []
            while pending:
                cls = pending.pop()
                if not (isinstance(cls, type) and issubclass(cls, pydantic.BaseModel)):
                    continue
                ns.setdefault(cls.__name__, cls)
                settled.append(cls)
                _rebuild(cls, ns)
            for cls in settled:
                if not cls.__pydantic_complete__:
                    _rebuild(cls, ns)
                if not cls.__pydantic_complete__:
                    _unsettled.append(cls)
    finally:
        _completion.running = False


def __getattr__(name):
    if name not in _MODEL_TO_MODULE:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    obj = _load(name)
    if name in _REBUILD_NAMES:
        _ensure_rebuilt()
    return obj


def __dir__():
    return sorted(set(globals()).union(_MODEL_TO_MODULE))
