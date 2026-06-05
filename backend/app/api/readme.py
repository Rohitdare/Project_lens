from fastapi import APIRouter, HTTPException, Depends
from ..schemas.repository import RepositoryRequest
from ..schemas.analysis import ReadmeResponse
from ..services.llm_service import LLMService
from ..generators.readme_generator import ReadmeGenerator
from ..analyzers.repository_analyzer import RepositoryAnalyzer

router = APIRouter(prefix="/readme", tags=["Generation"])

# Depend on services
def get_llm_service():
    return LLMService()

@router.post("", response_model=ReadmeResponse)
async def generate_readme(payload: RepositoryRequest, llm_service: LLMService = Depends(get_llm_service)):
    """
    Generates a high-quality README.md for the given repository.
    """
    try:
        analyzer = RepositoryAnalyzer()
        mock_file_paths = ["README.md", "backend/app/main.py", "frontend/index.html"]
        repo_name = payload.url.split("/")[-1].replace(".git", "") if "/" in payload.url else "unknown-repo"
        
        analysis = analyzer.analyze_repository(repo_name, mock_file_paths)
        
        generator = ReadmeGenerator(llm_service)
        readme_content = await generator.generate(
            repo_name=repo_name,
            languages=analysis["primary_language"],
            frameworks=analysis["detected_frameworks"],
            structure_summary=analysis["structure_summary"]
        )
        
        return ReadmeResponse(repository_name=repo_name, content=readme_content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
