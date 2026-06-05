import os
import httpx
from typing import Dict, Any, List

class GitHubService:
    def __init__(self, token: str = None):
        self.token = token or os.getenv("GITHUB_TOKEN")
        self.headers = {}
        if self.token:
            self.headers["Authorization"] = f"token {self.token}"
        self.client = httpx.AsyncClient(headers=self.headers, timeout=15.0)

    async def get_repository_info(self, owner: str, repo: str) -> Dict[str, Any]:
        """Fetch metadata for a repository."""
        url = f"https://api.github.com/repos/{owner}/{repo}"
        response = await self.client.get(url)
        response.raise_for_status()
        return response.json()

    async def get_repository_languages(self, owner: str, repo: str) -> Dict[str, int]:
        """Fetch languages list for a repository."""
        url = f"https://api.github.com/repos/{owner}/{repo}/languages"
        response = await self.client.get(url)
        response.raise_for_status()
        return response.json()

    async def get_repository_contents(self, owner: str, repo: str, path: str = "") -> List[Dict[str, Any]]:
        """Fetch contents of a repository path."""
        url = f"https://api.github.com/repos/{owner}/{repo}/contents/{path}"
        response = await self.client.get(url)
        response.raise_for_status()
        return response.json()

    async def close(self):
        await self.client.aclose()
