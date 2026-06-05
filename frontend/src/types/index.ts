export interface RepositoryAnalysisResponse {
  repo_name: str;
  languages: string[];
  frameworks: string[];
  important_files: string[];
}
// Fixing the 'str' type error to 'string'
export interface RepositoryAnalysisResponse {
  repo_name: string;
  languages: string[];
  frameworks: string[];
  important_files: string[];
}
