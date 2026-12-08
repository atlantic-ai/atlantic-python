from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .repository_wiki_state import RepositoryWikiState
from .repository_wiki_job import RepositoryWikiJob


class RepositoryWikiGeneration(BaseModel):
    """RepositoryWikiGeneration

    :param repository: repository
    :type repository: RepositoryWikiState
    :param job: job
    :type job: RepositoryWikiJob
    """

    repository: RepositoryWikiState
    job: RepositoryWikiJob
