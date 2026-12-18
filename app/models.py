from pydantic import BaseModel, Field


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
    text: str = Field(min_length=1)


class JobPost(ParsedJob):
    """A parsed job plus the original text, which our code attaches."""

    raw_text: str


class SavedJob(JobPost):
    """A job as stored in the database, with its id and save time."""

    id: int
    created_at: str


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
