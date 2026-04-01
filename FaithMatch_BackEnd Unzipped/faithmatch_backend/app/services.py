from datetime import datetime, timedelta, timezone

from sqlalchemy import func
from sqlalchemy.orm import Session

from . import models


ACTIVE_USER_STATUSES = {"active"}
SUCCESS_STATUSES = {"engaged", "married"}


def utcnow() -> datetime:
    return datetime.now(timezone.utc).replace(tzinfo=None)


def eligible_user_query(db: Session):
    return db.query(models.User).filter(
        models.User.status.in_(ACTIVE_USER_STATUSES),
        models.User.is_test.is_(False),
        models.User.is_deleted.is_(False),
        models.User.is_suspended.is_(False),
        models.User.is_signup_verified.is_(True),
    )


def get_hero_metrics(db: Session) -> dict:
    cutoff = utcnow() - timedelta(days=7)
    count = eligible_user_query(db).filter(models.User.created_at >= cutoff).count()
    return {
        "new_members_joined_week": count,
        "refreshed_at": utcnow(),
    }


def get_community_metrics(db: Session) -> dict:
    now = utcnow()
    active_cutoff = now - timedelta(days=30)

    eligible = eligible_user_query(db)

    active_members = eligible.filter(
        models.User.last_active_at.is_not(None),
        models.User.last_active_at >= active_cutoff,
    ).count()

    verified_profiles = eligible.filter(
        models.User.identity_verified.is_(True),
        models.User.church_verified.is_(True),
    ).count()

    countries = (
        eligible.filter(models.User.country.is_not(None), models.User.country != "")
        .with_entities(func.count(func.distinct(models.User.country)))
        .scalar()
        or 0
    )

    faith_based_marriages = (
        db.query(func.count(models.RelationshipStatusUpdate.id))
        .join(models.User, models.RelationshipStatusUpdate.user_id == models.User.id)
        .filter(
            models.RelationshipStatusUpdate.status.in_(SUCCESS_STATUSES),
            models.RelationshipStatusUpdate.is_verified.is_(True),
            models.User.status.in_(ACTIVE_USER_STATUSES),
            models.User.is_test.is_(False),
            models.User.is_deleted.is_(False),
            models.User.is_suspended.is_(False),
        )
        .scalar()
        or 0
    )

    success_numerator = faith_based_marriages
    success_denominator = eligible.filter(models.User.meaningful_conversation_reached.is_(True)).count()
    success_rate = round((success_numerator / success_denominator) * 100) if success_denominator else 0

    return {
        "active_members": active_members,
        "faith_based_marriages": faith_based_marriages,
        "verified_profiles": verified_profiles,
        "countries": countries,
        "success_rate": success_rate,
        "refreshed_at": now,
    }
