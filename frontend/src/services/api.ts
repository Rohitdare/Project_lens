import { RepositoryAnalysisResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

export async function analyzeRepository(repoUrl: string): Promise<RepositoryAnalysisResponse> {
  const response = await fetch(`${API_BASE_URL}/analyze`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ url: repoUrl }),
  });

  if (!response.ok) {
    const errData = await response.json().catch(() => ({ detail: 'Network error occurred' }));
    throw new Error(errData.detail || `Analysis failed: ${response.statusText}`);
  }

  const data = await response.json();
  
  // Map the backend's AnalysisResponse to the frontend's RepositoryAnalysisResponse layout
  return {
    repo_name: data.repository_name || 'unknown-repo',
    languages: data.languages ? data.languages.map((l: { language: string }) => l.language) : [],
    frameworks: data.detected_frameworks || [],
    important_files: [
      'README.md',
      'docker-compose.yml',
      '.gitignore',
      'backend/app/main.py'
    ]
  };
}
