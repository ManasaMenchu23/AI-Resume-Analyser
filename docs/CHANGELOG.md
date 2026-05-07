# Changelog

All notable project and lesson progress will be documented here.

Format follows a simple educational style so both technical and non-technical readers can track progress.

## [Unreleased]

## [0.1.0] - 2026-05-07

### Added

- Initial backend structure:
  - `backend/main.py`
  - `backend/schemas/resume.py`
  - `backend/services/extractor.py`
- FastAPI app with:
  - `GET /health`
  - `POST /extract`
- Pydantic schemas:
  - `Project`
  - `Education`
  - `ResumeProfile`
- Structured extraction service:
  - first-pass extraction
  - schema-guided repair retry
- Environment config support:
  - `.env` loading with override behavior
- Free-learning mode:
  - `MOCK_MODE=true`
  - deterministic mock profile response
- Root-level onboarding documentation:
  - `README.md`
- Lesson documentation:
  - `docs/LESSON_01.md`

### Fixed

- Corrected syntax/import typos blocking ASGI app startup
- Corrected OpenAI client call typos in extractor service
- Corrected schema typos (`min_length`, naming fixes)
- Resolved `EmailStr` dependency issue via `email-validator`
- Resolved stale environment variable behavior with dotenv override

### Known Notes

- If OpenAI quota is unavailable (`429 insufficient_quota`), keep `MOCK_MODE=true` for uninterrupted learning.
- If key errors appear (`401 invalid_api_key`), verify `.env` key value and restart server.

### Verification Performed

- Python syntax checks passed for backend files
- `/health` endpoint returned status OK
- `/extract` endpoint tested with PowerShell request body

---

## Versioning Plan

- `0.1.x`: Foundation and structured extraction learning
- `0.2.x`: Multi-provider support (OpenAI, Anthropic, Gemini)
- `0.3.x`: Streaming, retries, and resilience layer
- `0.4.x`: MCP integration and tool connectivity
