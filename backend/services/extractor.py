import json
import os
from typing import Any, Dict

from dotenv import load_dotenv
from openai import OpenAI
from openai import RateLimitError
from pydantic import ValidationError

from backend.schemas.resume import ResumeProfile

load_dotenv(override=True)

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
MOCK_MODE = os.getenv("MOCK_MODE", "true").lower() == "true"
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def _mock_resume_profile() -> ResumeProfile:
    """Free-learning fallback so the app works without paid API quota."""
    return ResumeProfile(
        name="John Doe",
        email="john.doe@gmail.com",
        phone="+1-555-0100",
        skills=["Python", "FastAPI", "SQL", "Docker"],
        experience_years=3.5,
        projects=[
            {
                "name": "Resume Parser",
                "description": "Extracts structured resume data using LLM pipelines.",
                "technologies": ["Python", "FastAPI", "Pydantic"],
            }
        ],
        education=[
            {
                "degree": "B.Tech in Computer Science",
                "institution": "XYZ University",
                "graduation_year": 2024,
            }
        ],
    )


def _schema_hint() -> Dict[str, Any]:
    return ResumeProfile.model_json_schema()


def _extract_once(raw_text: str) -> dict:
    system_prompt = (
        "You are a strict resume information extractor. "
        "Return ONLY valid JSON. No markdown, no explanations."
    )

    user_prompt = f"""
Extract resume data from this text and return JSON that matches this schema:

{json.dumps(_schema_hint(), indent=2)}

Resume text:
{raw_text}
"""

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content
    return json.loads(content)


def _repair_to_schema(invalid_output: dict, validation_error: ValidationError) -> dict:
    system_prompt = (
        "You are a JSON repair assistant. "
        "Return ONLY corrected JSON object, no markdown."
    )

    user_prompt = f"""
The following JSON failed validation for ResumeProfile.
Validation errors:
{validation_error.json(indent=2)}

Target schema:
{json.dumps(_schema_hint(), indent=2)}

Invalid JSON:
{json.dumps(invalid_output, indent=2)}

Fix it so it strictly matches the target schema.
"""

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
    )

    repaired = response.choices[0].message.content
    return json.loads(repaired)


def extract_resume_profile(raw_text: str) -> ResumeProfile:
    if MOCK_MODE:
        return _mock_resume_profile()

    first_output = _extract_once(raw_text)
    try:
        return ResumeProfile.model_validate(first_output)
    except ValidationError as first_err:
        repaired_output = _repair_to_schema(first_output, first_err)
        return ResumeProfile.model_validate(repaired_output)
    except RateLimitError:
        # If quota is exhausted, keep lessons unblocked with deterministic output.
        return _mock_resume_profile()
