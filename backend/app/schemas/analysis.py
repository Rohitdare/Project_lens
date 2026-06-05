from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class LanguageBreakdown(BaseModel):
    language: str
    percentage: float

class AnalysisResponse(BaseModel):
    repository_name: str
    primary_language: str
    languages: List[LanguageBreakdown]
    detected_frameworks: List[str]
    file_count: int
    estimated_loc: int
    structure_summary: str

class ReadmeResponse(BaseModel):
    repository_name: str
    content: str  # Generated README markdown

class ArchitectureResponse(BaseModel):
    repository_name: str
    content: str  # Generated Architecture markdown
    diagram: Optional[str] = None  # Mermaid.js diagram or text representation

class ScoreBreakdown(BaseModel):
    readability: int  # 1-100
    documentation_coverage: int  # 1-100
    structure_quality: int  # 1-100
    overall: int  # 1-100

class ScoreResponse(BaseModel):
    repository_name: str
    score: ScoreBreakdown
    feedback: List[str]
