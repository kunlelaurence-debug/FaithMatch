from datetime import datetime
from pydantic import BaseModel, Field


class HeroMetricsResponse(BaseModel):
    new_members_joined_week: int
    refreshed_at: datetime


class CommunityMetricsResponse(BaseModel):
    active_members: int
    faith_based_marriages: int
    verified_profiles: int
    countries: int
    success_rate: int = Field(description="Rounded whole-number percentage")
    refreshed_at: datetime


class SuccessStoryPublic(BaseModel):
    id: int
    first_name: str
    country: str | None
    relationship_outcome: str
    testimony_text: str
    profile_photo_url: str | None
    created_at: datetime


class SuccessStoryListResponse(BaseModel):
    stories: list[SuccessStoryPublic]


class SuccessStoryCreate(BaseModel):
    user_id: int | None = None
    first_name: str
    country: str | None = None
    relationship_outcome: str = Field(pattern="^(engaged|married)$")
    testimony_text: str = Field(min_length=30, max_length=2000)
    profile_photo_url: str | None = None


class SuccessStoryCreateResponse(BaseModel):
    id: int
    message: str


class SuccessStoryApproveResponse(BaseModel):
    id: int
    is_approved: bool
    approved_at: datetime


class HealthResponse(BaseModel):
    status: str
    app: str
    environment: str
