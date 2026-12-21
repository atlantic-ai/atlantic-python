from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .session_attachment import SessionAttachment

SessionEventKind = typing.Union[
    typing.Literal["user", "assistant", "tool", "approval", "notice", "error"],
    typing.Any,
]

SessionEventStatus = typing.Union[
    typing.Literal[
        "running", "done", "failed", "pending", "approved", "declined", "queued"
    ],
    typing.Any,
]


class SessionEvent(BaseModel):
    """SessionEvent

    :param id: id
    :type id: str
    :param seq: Position in the thread, counting up from 1.
    :type seq: float
    :param kind: `user`: what a member wrote. `assistant`: what the agent said. `tool`: something the agent looked up or did, from start to result. `approval`: a change the agent proposed, waiting for or carrying a member’s decision. `notice`: what happened outside the conversation, such as an approved change being made or a run the session started finishing. `error`: a reply the agent could not finish.
    :type kind: SessionEventKind
    :param text: The message, the agent’s words, or for an `approval` what the change is.
    :type text: str
    :param tool: For `tool` and `approval`: the action, such as `start_run`.
    :type tool: str
    :param input: For `tool` and `approval`: what the action was called with.
    :type input: Dict[str, Any]
    :param status: For `tool`: `running`, `done` or `failed`. For `approval`: `pending` until a member decides, then `approved` or `declined`; `failed` when the approved change could not be made. For `user` and `notice`: `queued` while it waits for the agent, which was answering when it was written; the agent reads it as soon as that answer ends, and the status is then null.
    :type status: SessionEventStatus
    :param output: For `tool` and `approval`: what the action did.
    :type output: str
    :param run_id: The run this entry started or is about.
    :type run_id: str
    :param author_user_id: The member who wrote the message or decided the approval.
    :type author_user_id: str
    :param author_name: That member’s name, or their email address without one.
    :type author_name: str
    :param approver_user_id: On a pending `approval` of an MCP command: the one member who may decide it, the member who ran the command. Null otherwise.
    :type approver_user_id: str
    :param approver_name: That member’s name, or their email address without one.
    :type approver_name: str
    :param attachments: Files a member’s message carries, in the order attached.
    :type attachments: List[SessionAttachment]
    :param created_at: created_at
    :type created_at: str
    :param updated_at: updated_at
    :type updated_at: str
    """

    id: str
    seq: float = Field(description="Position in the thread, counting up from 1.")
    kind: SessionEventKind = Field(
        description="`user`: what a member wrote. `assistant`: what the agent said. `tool`: something the agent looked up or did, from start to result. `approval`: a change the agent proposed, waiting for or carrying a member’s decision. `notice`: what happened outside the conversation, such as an approved change being made or a run the session started finishing. `error`: a reply the agent could not finish."
    )
    text: Optional[str] = Field(
        description="The message, the agent’s words, or for an `approval` what the change is."
    )
    tool: Optional[str] = Field(
        description="For `tool` and `approval`: the action, such as `start_run`."
    )
    input: Optional[Dict[str, Any]] = Field(
        description="For `tool` and `approval`: what the action was called with."
    )
    status: Optional[SessionEventStatus] = Field(
        description="For `tool`: `running`, `done` or `failed`. For `approval`: `pending` until a member decides, then `approved` or `declined`; `failed` when the approved change could not be made. For `user` and `notice`: `queued` while it waits for the agent, which was answering when it was written; the agent reads it as soon as that answer ends, and the status is then null."
    )
    output: Optional[str] = Field(
        description="For `tool` and `approval`: what the action did."
    )
    run_id: Optional[str] = Field(
        validation_alias="runId",
        serialization_alias="runId",
        description="The run this entry started or is about.",
    )
    author_user_id: Optional[str] = Field(
        validation_alias="authorUserId",
        serialization_alias="authorUserId",
        description="The member who wrote the message or decided the approval.",
    )
    author_name: Optional[str] = Field(
        validation_alias="authorName",
        serialization_alias="authorName",
        description="That member’s name, or their email address without one.",
    )
    approver_user_id: Optional[str] = Field(
        validation_alias="approverUserId",
        serialization_alias="approverUserId",
        description="On a pending `approval` of an MCP command: the one member who may decide it, the member who ran the command. Null otherwise.",
    )
    approver_name: Optional[str] = Field(
        validation_alias="approverName",
        serialization_alias="approverName",
        description="That member’s name, or their email address without one.",
    )
    attachments: List[SessionAttachment] = Field(
        description="Files a member’s message carries, in the order attached."
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    updated_at: str = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
