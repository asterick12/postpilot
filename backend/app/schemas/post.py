from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


class Platform(str, Enum):
    TWITTER = "twitter"
    LINKEDIN = "linkedin"
    INSTAGRAM = "instagram"
    REDDIT = "reddit"
    THREADS = "threads"


class Tone(str, Enum):
    INFORMATIVE = "informative"
    CONTROVERSIAL = "controversial"
    INSPIRATIONAL = "inspirational"
    HUMOROUS = "humorous"
    PROFESSIONAL = "professional"
    CASUAL = "casual"


class GenerateRequest(BaseModel):
    topic: str = Field(..., min_length=3, max_length=5000, description="Topic or article text to generate posts about")
    platforms: list[Platform] = Field(..., min_length=1, description="Target social media platforms")
    tone: Tone = Field(default=Tone.INFORMATIVE, description="Desired tone of the posts")
    context: Optional[str] = Field(default=None, max_length=1000, description="Additional context, thoughts, or presentation instructions")


class PlatformPost(BaseModel):
    platform: Platform
    content: str
    character_count: int
    hashtags: list[str]
    tips: str


class GenerateResponse(BaseModel):
    topic_summary: str
    posts: list[PlatformPost]
