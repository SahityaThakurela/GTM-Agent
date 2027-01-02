from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field , model_validator

class Platform(str, Enum):
    INSTAGRAM = "instagram"
    YOUTUBE = "youtube"

class RunStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    DONE = "done"
    PARTIAL = "partial"
    FAILED = "failed"

class StatSource(str, Enum):
    YOUTUBE_API = "youtube_api"
    PAGE = "page"
    UNKNOWN = "unknown"

class ReferenceProfile(BaseModel):
    platform: Platform
    handle: str
    url: str

class CreatorSearchFilters(BaseModel):
    platforms: list[Platform]
    niche: list[str]
    audience: str | None = None
    follower_min: int = Field(default=2000, ge=0)
    follower_max: int | None = Field(default=None, ge=0)
    max_results: int = Field(default=15, ge=1)
    exclude: list[str] = Field(default_factory=list)
    references: list[ReferenceProfile] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_follower_range(self):
        if(self.follower_max is not None and self.follower_max < self.follower_min):
            raise ValueError("max followers cannot be less than minimum followers")
        return self

class SearchQuery(BaseModel):
    platform: Platform
    query: str

class Candidate(BaseModel):
    id: str
    platform: Platform
    platform_key: str
    display_name: str
    url: str
    followers: int | None = None
    likes: int | None = None
    stat_source: StatSource = StatSource.UNKNOWN
    stat_checked_at: datetime | None = None
    evidence: str | None = None
    score: int | None = Field(default=None, ge=1, le=10)
    reason: str | None = None

class CandidateScore(BaseModel):
    candidate_id: str
    score: int = Field(ge=1, le=10)
    reason: str

class ScoringBatchResult(BaseModel):
    scores: list[CandidateScore]

class PipelineCounts(BaseModel):
    found: int = 0
    scored: int = 0
    shown: int = 0

class PipelineResult(BaseModel):
    run_id: str
    status: RunStatus
    shortlist: list[Candidate] = Field(default_factory=list)
    unknown: list[Candidate] = Field(default_factory=list)
    counts: PipelineCounts = Field(default_factory=PipelineCounts)
    cost_usd: float = Field(default=0.0, ge=0)
    error: str | None = None