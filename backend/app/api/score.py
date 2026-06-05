from fastapi import APIRouter, HTTPException
from ..schemas.repository import RepositoryRequest
from ..schemas.analysis import ScoreResponse
from ..scorers.documentation_scorer import DocumentationScorer

router = APIRouter(prefix="/score", tags=["Scoring"])
scorer = DocumentationScorer()

@router.post("", response_model=ScoreResponse)
async def score_repo(payload: RepositoryRequest):
    """
    Scores the quality of the codebase documentation.
    """
    try:
        # Mock folder search for demo
        mock_file_paths = [
            "README.md",
            "backend/app/main.py",
            "docs/architecture.md"
        ]
        repo_name = payload.url.split("/")[-1].replace(".git", "") if "/" in payload.url else "unknown-repo"
        score_result = scorer.score_documentation(repo_name, mock_file_paths)
        return score_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
