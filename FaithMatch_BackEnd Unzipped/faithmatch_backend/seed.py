from datetime import datetime, timedelta

from app.database import Base, SessionLocal, engine
from app import models

Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Avoid reseeding if data exists
if db.query(models.User).count() == 0:
    now = datetime.utcnow()

    users = [
        models.User(
            email="sarah@example.com",
            first_name="Sarah",
            country="Canada",
            created_at=now - timedelta(days=2),
            last_active_at=now - timedelta(hours=3),
            identity_verified=True,
            church_verified=True,
            conversations_started=8,
            meaningful_conversation_reached=True,
        ),
        models.User(
            email="david@example.com",
            first_name="David",
            country="United States",
            created_at=now - timedelta(days=5),
            last_active_at=now - timedelta(days=1),
            identity_verified=True,
            church_verified=True,
            conversations_started=5,
            meaningful_conversation_reached=True,
        ),
        models.User(
            email="miriam@example.com",
            first_name="Miriam",
            country="Nigeria",
            created_at=now - timedelta(days=10),
            last_active_at=now - timedelta(days=4),
            identity_verified=True,
            church_verified=False,
            conversations_started=3,
            meaningful_conversation_reached=False,
        ),
        models.User(
            email="testuser@example.com",
            first_name="Test",
            country="Canada",
            created_at=now - timedelta(days=1),
            last_active_at=now - timedelta(hours=1),
            is_test=True,
        ),
    ]
    db.add_all(users)
    db.commit()

    sarah = db.query(models.User).filter_by(email="sarah@example.com").first()
    david = db.query(models.User).filter_by(email="david@example.com").first()

    db.add(
        models.RelationshipStatusUpdate(
            user_id=sarah.id,
            partner_user_id=david.id,
            status="married",
            is_verified=True,
            source="admin",
            created_at=now - timedelta(days=1),
        )
    )
    db.add(
        models.SuccessStory(
            user_id=sarah.id,
            first_name="Sarah",
            country="Canada",
            relationship_outcome="married",
            testimony_text="FaithMatch helped me meet someone who genuinely shared my faith, values, and commitment to marriage. We are now joyfully married and grateful for the journey.",
            is_approved=True,
            approved_by="admin",
            approved_at=now - timedelta(hours=12),
            created_at=now - timedelta(days=1),
        )
    )
    db.commit()

print("Seed completed.")
db.close()
