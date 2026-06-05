from pydantic import BaseModel, HttpUrl
from typing import Optional, List, Dict

class RepositoryRequest(BaseModel):
    url: str
    branch: Optional[str] = "main"

class FileNode(BaseModel):
    name: str
    path: str
    type: str  # "file" or "dir"
    children: Optional[List['FileNode']] = None

class RepositoryMetadata(BaseModel):
    owner: str
    name: str
    description: Optional[str] = None
    languages: Dict[str, int] = {}
    default_branch: str = "main"
