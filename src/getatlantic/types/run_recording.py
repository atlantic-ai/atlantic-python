from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

RunRecordingKind = typing.Union[typing.Literal["video"], typing.Any]

RunRecordingSurface = typing.Union[typing.Literal["browser", "mobile"], typing.Any]

RunRecordingPlatform = typing.Union[typing.Literal["android", "ios"], typing.Any]


class RunRecording(BaseModel):
    """RunRecording

    :param kind: kind
    :type kind: RunRecordingKind
    :param id: The recording's id within the run., defaults to None
    :type id: str, optional
    :param surface: surface, defaults to None
    :type surface: RunRecordingSurface, optional
    :param platform: platform, defaults to None
    :type platform: RunRecordingPlatform, optional
    :param repository: repository, defaults to None
    :type repository: str, optional
    :param part_index: For a recording in several parts: this part, from 1., defaults to None
    :type part_index: float, optional
    :param part_count: part_count, defaults to None
    :type part_count: float, optional
    :param url: Where to download or play the video.
    :type url: str
    """

    kind: RunRecordingKind = Field(default="video")
    id: Optional[str] = Field(
        default=None, description="The recording's id within the run."
    )
    surface: Optional[RunRecordingSurface] = Field(default=None)
    platform: Optional[RunRecordingPlatform] = Field(default=None)
    repository: Optional[str] = Field(default=None)
    part_index: Optional[float] = Field(
        validation_alias="partIndex",
        serialization_alias="partIndex",
        default=None,
        description="For a recording in several parts: this part, from 1.",
    )
    part_count: Optional[float] = Field(
        validation_alias="partCount", serialization_alias="partCount", default=None
    )
    url: str = Field(description="Where to download or play the video.")
