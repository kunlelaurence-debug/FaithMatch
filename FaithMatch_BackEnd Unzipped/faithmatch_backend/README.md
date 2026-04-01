# FaithMatch Backend Starter

A production-oriented FastAPI backend starter for your Christian dating app landing page and trust metrics.

## What this backend includes

- Real **new members joined this week** metric
- Real **active members** metric
- Real **faith-based marriages** metric
- Real **verified profiles** metric
- Real **countries count** metric
- Real **success rate** metric
- **User-submitted success stories**
- **Admin approval workflow** for testimonials
- Auto-generated **OpenAPI schema** for frontend/integration use

## Stack

- FastAPI
- SQLAlchemy
- SQLite by default (easy to replace with PostgreSQL)

## Recommended production features this starter is already shaped for

- Excludes test, deleted, and suspended accounts from public counts
- Uses explicit eligibility logic for metrics
- Keeps moderation separate from public testimonial display
- Exposes simple REST endpoints suitable for app builders and landing pages

## Project structure

```text
faithmatch_backend/
├── app/
│   ├── config.py
│   ├── database.py
│   ├── deps.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── services.py
├── .env.example
├── README.md
├── requirements.txt
└── seed.py
```

## Quick start

### 1. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create your environment file

Copy `.env.example` to `.env` and update the values.

### 4. Seed example data

```bash
python seed.py
```

### 5. Run the API

```bash
uvicorn app.main:app --reload
```

### 6. Open the docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## Endpoints

### Public

- `GET /health`
- `GET /metrics/hero`
- `GET /metrics/community`
- `GET /success-stories?limit=6`
- `POST /success-stories`

### Admin

Requires header:

```text
X-Admin-API-Key: your-admin-key
```

- `GET /admin/pending-success-stories`
- `POST /admin/success-stories/{story_id}/approve`

## Metric definitions in this starter

### New members joined this week
Counts eligible users created in the last 7 days.

### Active members
Counts eligible users active in the last 30 days using `last_active_at`.

### Faith-based marriages
Counts verified relationship status updates with status `engaged` or `married`.

### Verified profiles
Counts eligible users with both `identity_verified = true` and `church_verified = true`.

### Countries count
Counts distinct countries among eligible users.

### Success rate
Calculated as:

```text
verified successes / users who reached meaningful conversation stage * 100
```

Rounded to the nearest whole number.

## What you should add next for production

- PostgreSQL instead of SQLite
- Proper user authentication (JWT/session)
- Rate limiting
- Audit logging
- Admin dashboard
- Background jobs / caching
- Email notifications for submitted stories
- Upload storage for profile photos
- Server-side validation for profanity/spam moderation
- Analytics events and fraud detection

## Example frontend usage

### Fetch hero metric

```javascript
const res = await fetch('http://127.0.0.1:8000/metrics/hero');
const data = await res.json();
console.log(data.new_members_joined_week);
```

### Fetch community metrics

```javascript
const res = await fetch('http://127.0.0.1:8000/metrics/community');
const data = await res.json();
console.log(data.active_members, data.verified_profiles);
```

### Submit a success story

```javascript
await fetch('http://127.0.0.1:8000/success-stories', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    first_name: 'Grace',
    country: 'Canada',
    relationship_outcome: 'engaged',
    testimony_text: 'FaithMatch helped me connect with someone who truly shares my values and commitment to Christ.'
  })
});
```

## Notes for connecting this to your app builder

Because this backend exposes standard REST endpoints and OpenAPI automatically, it is suitable for connecting to frontend builders or external integrations.

When you are ready, I can also help you generate:

- PostgreSQL version
- Render/Railway deployment config
- JWT auth version
- Admin moderation dashboard
- webhook/event version
