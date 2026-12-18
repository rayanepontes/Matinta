
from typing import TypedDict


class JobState(TypedDict):
    job_title: str
    company: str
    job_description: str
    requirements: list[str]
    analysis_result: str | None
