from __future__ import annotations
import typing
from typing import Any

ListWikiEntriesRequestSort = typing.Union[
    typing.Literal[
        "recently_applied",
        "recently_updated",
        "confidence",
        "receipt_count",
        "application_count",
    ],
    typing.Any,
]
