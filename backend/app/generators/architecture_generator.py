from ..services.llm_service import LLMService
from ..prompts.architecture_prompt import ARCHITECTURE_SYSTEM_PROMPT, ARCHITECTURE_USER_TEMPLATE

class ArchitectureGenerator:
    def __init__(self, llm_service: LLMService):
        self.llm = llm_service

    async def generate(self, repo_name: str, languages: str, frameworks: List[str], structure_summary: str) -> str:
        user_prompt = ARCHITECTURE_USER_TEMPLATE.format(
            repo_name=repo_name,
            languages=languages,
            frameworks=", ".join(frameworks) if frameworks else "None",
            structure_summary=structure_summary
        )
        return await self.llm.generate_text(ARCHITECTURE_SYSTEM_PROMPT, user_prompt)
