from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .run_recording import RunRecording


class RunRecordings(BaseModel):
    """RunRecordings

    :param artifacts: artifacts
    :type artifacts: List[RunRecording]
    """

    artifacts: List[RunRecording]
