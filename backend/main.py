from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, ValidationError

from backend.services.extractor import extract_resume_profile

app = FastAPI(title="AI Resume Analyser API", version="0.1.0")


class ExtractRequest(BaseModel):
    raw_text: str = Field(..., min_length=20, description="Raw resume text")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/extract")
def extract(req: ExtractRequest):
    try:
        profile = extract_resume_profile(req.raw_text)
        return {"success": True, "profile": profile.model_dump()}
    except ValidationError as err:
        raise HTTPException(
            status_code=422,
            detail={
                "message": "Model output did not match schema after retry.",
                "errors": err.errors(),
            },
        )
    except Exception as err:
        raise HTTPException(status_code=500, detail=str(err))