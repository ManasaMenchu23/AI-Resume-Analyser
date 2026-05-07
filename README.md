# AI Resume Analyser

This project helps turn a resume (plain text) into clear, structured information.

It is designed for learning and building at the same time. Even if you are new to coding, this guide explains what is happening in simple words.

## What This Project Does

The app reads unstructured resume text such as:

"John Doe, Python developer, 3 years experience, B.Tech..."

and converts it into a clean structured format like:

- Name
- Email
- Phone
- Skills
- Experience in years
- Projects
- Education

This is useful because software can work much better with structured data than with raw paragraphs.

## Current Status (What Is Already Built)

We have completed the first backend version:

- A running API server using FastAPI
- A health endpoint to check if the server is alive
- An extract endpoint to parse resume text
- Pydantic schema validation (strict data checks)
- Retry flow for invalid model output
- Free learning mode (`MOCK_MODE=true`) so you can continue without paid API usage

## Project Folder Overview

- `backend/main.py`  
  API endpoints (`/health`, `/extract`)

- `backend/schemas/resume.py`  
  Data structure definitions (schema)

- `backend/services/extractor.py`  
  Resume extraction logic (LLM + fallback/mock)

- `.env`  
  Configuration values (API key, model name, mock mode)

## Key Concepts in Simple Words

- **Schema**: A strict template of what fields must exist in the output.
- **Validation**: Checking whether data follows the schema rules.
- **Unstructured text**: Free text written by humans.
- **Structured output**: Predictable JSON fields software can use.
- **Mock mode**: Fake but valid output used for free learning when API quota is unavailable.

## Setup (Step-by-Step)

## 1) Go to project folder

Open terminal in:

`C:\AI Resume Analyser`

## 2) Install required packages

Run:

```powershell
pip install fastapi uvicorn pydantic openai python-dotenv email-validator
```

## 3) Create `.env` file in project root

Add this:

```env
OPENAI_API_KEY=your_real_openai_key_if_available
OPENAI_MODEL=gpt-4.1-mini
MOCK_MODE=true
```

If you want free learning only, keep `MOCK_MODE=true`.

## 4) Start the server

```powershell
uvicorn backend.main:app --reload
```

You should see a line like:

`Uvicorn running on http://127.0.0.1:8000`

## 5) Test server health

Open browser:

`http://127.0.0.1:8000/health`

Expected response:

```json
{"status":"ok"}
```

## 6) Test resume extraction

Run in PowerShell:

```powershell
Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/extract" -ContentType "application/json" -Body (@{ raw_text = "John Doe Email: john.doe@gmail.com Phone: +1-555-0100 Skills: Python, FastAPI, SQL, Docker Experience: 3.5 years Projects: Resume parser in Python using LLMs. Education: B.Tech in Computer Science, XYZ University, 2024" } | ConvertTo-Json)
```

Expected output:

- `success: true`
- `profile` object with structured fields

## Common Errors and Easy Fixes

- **Site not reachable**
  - Server is not running. Start `uvicorn` first.

- **401 invalid_api_key**
  - API key is wrong or placeholder text is used.
  - Replace with real key in `.env`.

- **429 insufficient_quota**
  - Account quota/billing limit reached.
  - Use `MOCK_MODE=true` to continue learning for free.

- **Missing body / Field required**
  - Request body not sent correctly.
  - Use the exact command in this README.

- **email-validator missing**
  - Install with:
    `pip install email-validator`

## Learning Roadmap (Planned Next Lessons)

1. Structured outputs: JSON mode vs strict schema enforcement
2. Multi-provider integration: OpenAI, Anthropic, Gemini
3. Streaming responses with SSE
4. Retry, timeout, rate-limit handling
5. FastAPI production patterns
6. MCP basics and simple MCP server

## For Non-Technical Readers

Think of this project like a smart form-filling assistant:

- Input: messy resume text
- Output: neat fields in a standard format

That standard format can then be used for:

- Matching resumes to jobs
- Finding skill gaps
- Recommending improvements

## Security Notes

- Never share your API key publicly.
- Keep `.env` private.
- Ensure `.env` is listed in `.gitignore`.

## Quick Run Checklist

- [ ] Dependencies installed
- [ ] `.env` created
- [ ] `MOCK_MODE=true` for free mode
- [ ] Server started with `uvicorn`
- [ ] `/health` returns `ok`
- [ ] `/extract` returns structured JSON

---

If you are joining this project mid-way, start from **Setup** and **Quick Run Checklist** first.
