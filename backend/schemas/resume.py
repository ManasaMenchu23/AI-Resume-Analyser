from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional


class Project(BaseModel):
    name: str = Field(..., min_length=1, description="The name of the project")
    description: Optional[str] = Field(None, description="Short project summary")
    technologies: List[str] = Field(default_factory=list, description="Tech stack used")


class Education(BaseModel):
    degree: str = Field(..., min_length=1, description="Degree name")
    institution: str = Field(..., min_length=1, description="Institution name")
    graduation_year: Optional[int] = Field(None, ge=1900, le=2100)


class ResumeProfile(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    phone: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    experience_years: float = Field(..., ge=0, le=80)
    projects: List[Project] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)