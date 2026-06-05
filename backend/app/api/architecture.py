from fastapi import APIRouter, HTTPException, Depends
from ..schemas.repository import RepositoryRequest
from ..schemas.analysis import ArchitectureResponse
from ..services.llm_service import LLMService
from ..generators.architecture_generator import ArchitectureGenerator
from ..analyzers.repository_analyzer import RepositoryAnalyzer

router = APIRouter(prefix="/architecture", tags=["Generation"])

def get_llm_service():
    return LLMService()

@router.post("", response_model=ArchitectureResponse)
async def generate_architecture(payload: RepositoryRequest, llm_service: LLMService = Depends(get_llm_service)):
    """
    Generates architecture documentation and a Mermaid.js diagram.
    """
    try:
        analyzer = RepositoryAnalyzer()
        mock_file_paths = ["README.md", "backend/app/main.py", "frontend/index.html"]
        repo_name = payload.url.split("/")[-1].replace(".git", "") if "/" in payload.url else "unknown-repo"
        
        analysis = analyzer.analyze_repository(repo_name, mock_file_paths)
        
        generator = ArchitectureGenerator(llm_service)
        arch_content = await generator.generate(
            repo_name=repo_name,
            languages=analysis["primary_language"],
            frameworks=analysis["detected_frameworks"],
            structure_summary=analysis["structure_summary"]
        )
        
        # Simple sample sequence diagram to showcase premium content
        sample_diagram = """
sequenceDiagram
    User->>Frontend: Request Analysis
    Frontend->>Backend: Post Repo URL
    Backend->>GitHub Service: Fetch Files
    GitHub Service-->>Backend: Files Metadata
    Backend->>Repository Analyzer: Parse Code Structure
    Repository Analyzer-->>Backend: Languages & Frameworks
    Backend->>LLM Service: Generate Documentation
    LLM Service-->>Backend: Markdown Content
    Backend-->>Frontend: Render Dashboard
        """
        
        return ArchitectureResponse(
            repository_name=repo_name,
            content=arch_content,
            diagram=sample_diagram.strip()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
