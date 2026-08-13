from typing import List, Literal
from pydantic import BaseModel, Field

class Task(BaseModel):
    id: int
    section: str
    section_type: str = "content"
    goal: str
    bullets: List[str] = Field(..., min_length=3, max_length=5)
    target_words: int = Field(..., ge=120, le=550)
    tags: List[str] = Field(default_factory=list)
    requires_research: bool = False
    requires_citation: bool = False
    requires_code: bool = False

class Plan(BaseModel):
    title: str
    audience: str
    tone: str
    blog_kind: Literal["explainer", "tutorial", "news_roundup", "comparison", "system_design"] = "explainer"
    constraints: List[str] = Field(default_factory=list)
    tasks: List[Task]
