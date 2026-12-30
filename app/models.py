from typing import Annotated, Literal, Self

from pydantic import BaseModel, Field, StringConstraints, model_validator

# A job post longer than this is rejected, so one request can't run up a big bill.
MAX_POST_CHARS = 50_000
SQLITE_MAX_INTEGER = 2**63 - 1

PostText = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=MAX_POST_CHARS),
]


class HealthResponse(BaseModel):
    status: Literal["ok"]


class ErrorResponse(BaseModel):
    """The body FastAPI sends with an error status, like 404 or 502."""

    detail: str


class SalaryRange(BaseModel):
    min: int | None = None
    max: int | None = None


class ParsedJob(BaseModel):
    """The fields Claude extracts from a job post. No raw_text."""

    title: str
    company: str
    location: str | None = None
    remote: bool = False
    must_haves: list[str] = Field(default_factory=list)
    nice_to_haves: list[str] = Field(default_factory=list)
    salary: SalaryRange | None = None


class ParseRequest(BaseModel):
    text: PostText


class JobPost(ParsedJob):
    """A parsed job plus the original text, which our code attaches."""

    raw_text: str


class SavedJob(JobPost):
    """A job as stored in the database, with its id and save time."""

    id: int
    created_at: str


class JobSummary(BaseModel):
    """A saved job without its (long) raw_text, for list views."""

    id: int
    title: str
    company: str
    location: str | None = None
    remote: bool = False
    salary: SalaryRange | None = None
    created_at: str


JobSort = Literal["newest", "oldest"]


class JobPage(BaseModel):
    """One page of saved jobs, plus how many match the request in total."""

    items: list[JobSummary]
    total: int


class Bullet(BaseModel):
    """One resume bullet from your master profile."""

    id: str
    text: str
    tags: list[str] = Field(default_factory=list)


class Role(BaseModel):
    """One job you've held, with its resume bullets."""

    company: str
    title: str
    start: str
    end: str | None = None
    bullets: list[Bullet] = Field(default_factory=list)


class Skill(BaseModel):
    """A skill you really have, whether or not a bullet mentions it."""

    name: str
    category: str | None = None


class Profile(BaseModel):
    """Your master profile: the only source of facts about you."""

    roles: list[Role] = Field(default_factory=list)
    skills: list[Skill] = Field(default_factory=list)


class Suggestion(BaseModel):
    """One tailored rewrite of a profile bullet."""

    source_id: str  # id of the Bullet this came from
    original: str
    suggested: str
    reason: str


class DiffSegment(BaseModel):
    """A run of words and what happened to it between original and suggested."""

    op: Literal["keep", "remove", "add"]
    text: str


class Flag(BaseModel):
    """Something in a rewrite that the original bullet does not support."""

    kind: Literal[
        "new_number", "unknown_skill", "borrowed_skill", "unsupported_claim", "unverified"
    ]
    # the offending text, e.g. "90" or "GraphQL"; for unsupported_claim, the judge's phrase
    text: str


class JudgeVerdict(BaseModel):
    """What the judge returns for one rewrite. Both fields are required, so gaps raise an error."""

    supported: bool
    unsupported_claims: list[str]  # phrases copied from the rewrite

    @model_validator(mode="after")
    def fields_must_agree(self) -> Self:
        if self.supported and self.unsupported_claims:
            raise ValueError("supported is true, but unsupported_claims is not empty")
        if not self.supported and not self.unsupported_claims:
            raise ValueError("supported is false, but unsupported_claims is empty")
        return self


class SourceRole(BaseModel):
    """The profile role a suggestion's bullet belongs to."""

    company: str
    title: str


class DiffedSuggestion(Suggestion):
    """A Suggestion plus the word-level diff and rule flags our own code computed."""

    source_role: SourceRole
    diff: list[DiffSegment]
    flags: list[Flag] = Field(default_factory=list)


class TailorResult(BaseModel):
    """What Claude returns from one tailor call."""

    suggestions: list[Suggestion]


class DiffedTailorResult(BaseModel):
    """What POST /tailor returns: Claude's suggestions plus our computed diffs."""

    suggestions: list[DiffedSuggestion]


class RequirementMatch(BaseModel):
    """One job requirement and whether your profile covers it."""

    requirement: str
    matched: bool
    source_id: str | None = None


class RequirementGroup(BaseModel):
    """A list of requirements and how many matched, shaped for one card in the UI."""

    items: list[RequirementMatch]
    matched: int
    missing: int


class JobMatch(BaseModel):
    """What GET /jobs/{job_id}/match returns: how your profile covers a job's requirements."""

    must_haves: RequirementGroup
    nice_to_haves: RequirementGroup


class TailorStartEvent(BaseModel):
    """First stream event: how many suggestions are coming."""

    total: int


class TailorDoneEvent(BaseModel):
    """Last stream event when every suggestion was sent."""

    count: int


class TailorStreamEvents(BaseModel):
    """Documents the events POST /tailor/stream sends, so the front end gets their types."""

    start: TailorStartEvent
    suggestion: DiffedSuggestion
    done: TailorDoneEvent
    error: ErrorResponse


class TailorRequest(BaseModel):
    """Body of POST /tailor."""

    job_id: int = Field(gt=0, le=SQLITE_MAX_INTEGER)
