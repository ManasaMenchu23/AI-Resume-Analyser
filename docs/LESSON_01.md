# Lesson 01: Structured Resume Extraction (Beginner Friendly)

## Lesson Goal

Build a backend endpoint that converts resume text into structured JSON using schema validation.

By the end of this lesson, you can:

- Understand schema and validation in simple terms
- Run a FastAPI backend
- Send a resume text request to an API
- Receive structured output that follows strict rules
- Continue development for free using mock mode

## Why This Lesson Matters

LLM apps are powerful, but raw model output is often inconsistent.

To build reliable apps, we need:

1. A **schema** (clear expected structure)
2. A **validator** (strict checker)
3. A **fallback/retry strategy** (for bad outputs or API limits)

This lesson implements all three.

## Final Feature Built

`POST /extract`

- Input: unstructured `raw_text` resume content
- Output: validated `ResumeProfile` JSON

Also built:

- `GET /health` for server health checks
- Free mode using `MOCK_MODE=true`

## Files Covered in This Lesson

- `backend/schemas/resume.py`
- `backend/services/extractor.py`
- `backend/main.py`
- `.env`

## Step-by-Step Build Log

## Step 1: Create project structure

Created:

- `backend/`
- `backend/schemas/`
- `backend/services/`

Purpose:

- Separate API layer, schema layer, and service logic cleanly.

## Step 2: Install dependencies

Installed:

- `fastapi`
- `uvicorn`
- `pydantic`
- `openai`
- `python-dotenv`
- `email-validator`

Purpose:

- Run API server, define schema, call LLM APIs, load env config, validate emails.

## Step 3: Add environment configuration

`.env` contains:

```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4.1-mini
MOCK_MODE=true
```

Purpose:

- Keep secrets and runtime config outside source code.

## Step 4: Define strict schema (`resume.py`)

Created Pydantic models:

- `Project`
- `Education`
- `ResumeProfile`

Important validation example:

```python
experience_years: float = Field(..., ge=0, le=80)
```

Meaning:

- Required field
- Must be numeric
- Must be between 0 and 80

## Step 5: Create extraction service (`extractor.py`)

Implemented:

- `_schema_hint()` to generate JSON schema from Pydantic model
- `_extract_once()` to request JSON extraction from model
- `_repair_to_schema()` to fix invalid output with one retry
- `extract_resume_profile()` to validate and return final profile

Also added:

- `load_dotenv(override=True)` to avoid stale env values
- `MOCK_MODE` free-learning fallback

## Step 6: Expose API routes (`main.py`)

Implemented:

- `GET /health` -> returns `{"status":"ok"}`
- `POST /extract` -> calls extraction service and returns structured profile

## Step 7: Test flow end-to-end

Health test:

- browser: `http://127.0.0.1:8000/health`
- expected: `{"status":"ok"}`

Extract test:

- PowerShell `Invoke-RestMethod` with JSON body
- expected: `success: true` and `profile`

## Issues Encountered (And Fixes)

## 1) Server import/syntax errors

Cause:

- Typo and syntax mistakes in code.

Fix:

- Corrected imports, variable names, and method names.

## 2) `email-validator` missing

Cause:

- `EmailStr` depends on extra package.

Fix:

- Installed `email-validator`.

## 3) 401 invalid API key

Cause:

- Placeholder/invalid key or stale env value.

Fix:

- Updated `.env` with real key.
- Used `load_dotenv(override=True)`.

## 4) 429 insufficient quota

Cause:

- No available API quota.

Fix:

- Added free `MOCK_MODE=true` path to continue learning without payment.

## 5) Request body missing

Cause:

- `$body` not available in current terminal context.

Fix:

- Used inline JSON body command.

## What We Learned in Lesson 01

- Schema = expected shape of data
- Validation = strict checking against schema rules
- FastAPI route wiring
- Service-layer design
- Retry/fallback strategy
- Real-world debugging of API integration

## Acceptance Criteria (Lesson Complete Checklist)

- [x] Server starts with `uvicorn`
- [x] `/health` endpoint works
- [x] `/extract` endpoint works
- [x] Schema validation active
- [x] Free mode available via `MOCK_MODE=true`

## Homework (Before Lesson 02)

1. Add `certifications: List[str]` to `ResumeProfile`
2. Add `confidence: float` between 0 and 1
3. Update mock response to include these fields
4. Test `/extract` again and verify new fields return correctly

## Next Lesson Preview

Lesson 02 will compare:

- JSON mode only vs strict schema validation
- Why strict output pipelines are safer in real apps
