from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy.orm import Session

from .config import settings
from .database import Base, engine, get_db
from .deps import require_admin_api_key
from . import models, schemas, services

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description=(
        "Backend API for FaithMatch public trust metrics, success stories, and admin moderation. "
        "Designed to be consumed by a landing page or app frontend."
    ),
)


@app.get("/health", response_model=schemas.HealthResponse, tags=["system"])
def health_check():
    return {
        "status": "ok",
        "app": settings.app_name,
        "environment": settings.environment,
    }


@app.get("/metrics/hero", response_model=schemas.HeroMetricsResponse, tags=["metrics"])
def hero_metrics(db: Session = Depends(get_db)):
    return services.get_hero_metrics(db)


@app.get("/metrics/community", response_model=schemas.CommunityMetricsResponse, tags=["metrics"])
def community_metrics(db: Session = Depends(get_db)):
    return services.get_community_metrics(db)


@app.get("/success-stories", response_model=schemas.SuccessStoryListResponse, tags=["success stories"])
def list_success_stories(
    limit: int = Query(default=6, ge=1, le=20),
    db: Session = Depends(get_db),
):
    stories = (
        db.query(models.SuccessStory)
        .filter(models.SuccessStory.is_approved.is_(True))
        .order_by(models.SuccessStory.created_at.desc())
        .limit(limit)
        .all()
    )
    return {"stories": stories}


@app.post(
    "/success-stories",
    response_model=schemas.SuccessStoryCreateResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["success stories"],
)
def create_success_story(payload: schemas.SuccessStoryCreate, db: Session = Depends(get_db)):
    story = models.SuccessStory(
        user_id=payload.user_id,
        first_name=payload.first_name.strip(),
        country=(payload.country or "").strip() or None,
        relationship_outcome=payload.relationship_outcome,
        testimony_text=payload.testimony_text.strip(),
        profile_photo_url=payload.profile_photo_url,
        is_approved=False,
    )
    db.add(story)
    db.commit()
    db.refresh(story)
    return {
        "id": story.id,
        "message": "Success story submitted and awaiting admin approval.",
    }


@app.post(
    "/admin/success-stories/{story_id}/approve",
    response_model=schemas.SuccessStoryApproveResponse,
    tags=["admin"],
    dependencies=[Depends(require_admin_api_key)],
)
def approve_success_story(story_id: int, db: Session = Depends(get_db)):
    story = db.query(models.SuccessStory).filter(models.SuccessStory.id == story_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="Success story not found.")

    story.is_approved = True
    story.approved_by = "admin"
    story.approved_at = datetime.utcnow()
    db.commit()
    db.refresh(story)

    return {
        "id": story.id,
        "is_approved": story.is_approved,
        "approved_at": story.approved_at,
    }


@app.get("/admin/pending-success-stories", tags=["admin"], dependencies=[Depends(require_admin_api_key)])
def pending_success_stories(db: Session = Depends(get_db)):
    stories = (
        db.query(models.SuccessStory)
        .filter(models.SuccessStory.is_approved.is_(False))
        .order_by(models.SuccessStory.created_at.desc())
        .all()
    )
    return {"stories": stories}
