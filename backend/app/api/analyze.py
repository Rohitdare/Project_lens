from fastapi import APIRouter, HTTPException
from ..schemas.repository import RepositoryRequest
from ..schemas.analysis import AnalysisResponse
from ..analyzers.repository_analyzer import RepositoryAnalyzer

router = APIRouter(prefix="/analyze", tags=["Analysis"])
analyzer = RepositoryAnalyzer()

@router.post("", response_model=AnalysisResponse)
async def analyze_repo(payload: RepositoryRequest):
    """
    Simulates fetching files from repository and performs language/framework analysis.
    """
    try:
        # Mock repository file listing for demo/simulation
        mock_file_paths = [
            "README.md",
            "backend/app/main.py",
            "backend/app/api/analyze.py",
            "frontend/index.html",
            "frontend/style.css",
            "frontend/app.js",
            "docker-compose.yml",
            ".gitignore"
        ]
        
        repo_name = payload.url.split("/")[-1].replace(".git", "") if "/" in payload.url else "unknown-repo"
        analysis_result = analyzer.analyze_repository(
            repo_name=repo_name,
            file_paths=mock_file_paths
        )
        return analysis_result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
