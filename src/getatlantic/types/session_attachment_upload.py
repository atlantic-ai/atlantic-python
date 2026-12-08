from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .session_attachment import SessionAttachment
from .session_upload_grant import SessionUploadGrant


class SessionAttachmentUpload(BaseModel):
    """SessionAttachmentUpload

    :param attachment: attachment
    :type attachment: SessionAttachment
    :param upload: upload
    :type upload: SessionUploadGrant
    """

    attachment: SessionAttachment
    upload: SessionUploadGrant
