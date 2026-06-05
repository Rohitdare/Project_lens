import React, { useState } from 'react';
import { Navbar } from '../components/Navbar';
import { PageContainer } from '../components/PageContainer';
import { RepositoryInput } from '../components/RepositoryInput';
import { AnalyzeButton } from '../components/AnalyzeButton';
import { LoadingSpinner } from '../components/LoadingSpinner';
import { ErrorMessage } from '../components/ErrorMessage';
import { analyzeRepository } from '../services/api';
import { RepositoryAnalysisResponse } from '../types';
import { Terminal, CheckCircle2, ArrowLeft } from 'lucide-react';

export const App: React.FC = () => {
  const [page, setPage] = useState<'landing' | 'analysis'>('landing');
  const [repoUrl, setRepoUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<RepositoryAnalysisResponse | null>(null);

  const handleStartAnalysis = async (urlToAnalyze: string) => {
    if (!urlToAnalyze.trim()) return;
    
    setPage('analysis');
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await analyzeRepository(urlToAnalyze);
      setResult(response);
    } catch (err: any) {
      setError(err.message || 'An unexpected error occurred during codebase analysis.');
    } finally {
      setLoading(false);
    }
  };

  const handleFormSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    handleStartAnalysis(repoUrl);
  };

  const handleBackToLanding = () => {
    setPage('landing');
    setError(null);
    setResult(null);
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 transition-colors duration-200 dark:bg-slate-950 dark:text-slate-100">
      <Navbar onGoHome={handleBackToLanding} />

      {page === 'landing' ? (
        <PageContainer className="flex flex-col items-center justify-center py-20 text-center">
          <div className="fade-in max-w-2xl space-y-8">
            <div className="space-y-4">
              <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-full bg-blue-100 dark:bg-blue-900/30">
                <Terminal className="h-6 w-6 text-blue-600 dark:text-blue-500" />
              </div>
              <h1 className="text-4xl font-extrabold tracking-tight sm:text-5xl">
                Codebase insights, <span className="bg-gradient-to-r from-blue-600 to-indigo-500 bg-clip-text text-transparent dark:from-blue-500 dark:to-indigo-400">instantly visible</span>
              </h1>
              <p className="text-lg text-slate-500 dark:text-slate-400">
                Provide a GitHub repository link to inspect framework layouts, languages, and structural architecture.
              </p>
            </div>

            <form onSubmit={handleFormSubmit} className="mx-auto flex max-w-xl flex-col items-center gap-3 sm:flex-row">
              <div className="w-full sm:flex-1">
                <RepositoryInput 
                  value={repoUrl} 
                  onChange={setRepoUrl} 
                  disabled={loading} 
                />
              </div>
              <AnalyzeButton loading={loading} disabled={!repoUrl.trim()} />
            </form>
          </div>
        </PageContainer>
      ) : (
        <PageContainer className="fade-in max-w-3xl space-y-6">
          <div className="flex items-center space-x-2">
            <button 
              onClick={handleBackToLanding}
              className="flex items-center space-x-1 text-sm text-slate-500 transition hover:text-slate-800 dark:text-slate-400 dark:hover:text-slate-200"
            >
              <ArrowLeft className="h-4 w-4" />
              <span>Back to search</span>
            </button>
          </div>

          <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900">
            <h2 className="text-xl font-bold mb-4">Analyze Repository</h2>
            
            <form onSubmit={handleFormSubmit} className="flex flex-col items-center gap-3 sm:flex-row mb-6">
              <div className="w-full sm:flex-1">
                <RepositoryInput 
                  value={repoUrl} 
                  onChange={setRepoUrl} 
                  disabled={loading} 
                />
              </div>
              <AnalyzeButton loading={loading} disabled={!repoUrl.trim() || loading} />
            </form>

            {loading && <LoadingSpinner />}

            {error && <ErrorMessage message={error} />}

            {result && !loading && (
              <div className="fade-in mt-4 space-y-4 rounded-lg border border-slate-100 bg-slate-50/50 p-5 dark:border-slate-800/50 dark:bg-slate-950/50">
                <div className="flex items-center space-x-2 text-green-600 dark:text-green-500">
                  <CheckCircle2 className="h-5 w-5" />
                  <span className="font-semibold text-sm">Analysis Complete</span>
                </div>

                <div className="border-t border-slate-200 pt-4 dark:border-slate-800 space-y-4">
                  <div>
                    <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Repository Name</h4>
                    <p className="mt-1 text-base font-semibold">{result.repo_name}</p>
                  </div>

                  <div>
                    <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Languages</h4>
                    <div className="mt-1 flex flex-wrap gap-1.5">
                      {result.languages.length > 0 ? (
                        result.languages.map((lang) => (
                          <span key={lang} className="inline-flex items-center rounded-md bg-blue-50 px-2 py-1 text-xs font-medium text-blue-700 ring-1 ring-inset ring-blue-700/10 dark:bg-blue-900/20 dark:text-blue-400 dark:ring-blue-500/20">
                            {lang}
                          </span>
                        ))
                      ) : (
                        <span className="text-sm text-slate-500">No languages detected</span>
                      )}
                    </div>
                  </div>

                  <div>
                    <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Detected Frameworks</h4>
                    <div className="mt-1 flex flex-wrap gap-1.5">
                      {result.frameworks.length > 0 ? (
                        result.frameworks.map((fw) => (
                          <span key={fw} className="inline-flex items-center rounded-md bg-slate-100 px-2 py-1 text-xs font-medium text-slate-600 ring-1 ring-inset ring-slate-500/10 dark:bg-slate-800/40 dark:text-slate-400 dark:ring-slate-500/20">
                            {fw}
                          </span>
                        ))
                      ) : (
                        <span className="text-sm text-slate-500">No frameworks detected</span>
                      )}
                    </div>
                  </div>

                  <div>
                    <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-400">Important Files</h4>
                    <ul className="mt-2 divide-y divide-slate-100 dark:divide-slate-800 border border-slate-200 dark:border-slate-800 rounded-md text-sm bg-white dark:bg-slate-900">
                      {result.important_files.length > 0 ? (
                        result.important_files.map((file) => (
                          <li key={file} className="px-3 py-2 text-slate-600 dark:text-slate-300 font-mono text-xs">
                            {file}
                          </li>
                        ))
                      ) : (
                        <li className="px-3 py-2 text-slate-500">No files tracked</li>
                      )}
                    </ul>
                  </div>
                </div>
              </div>
            )}
          </div>
        </PageContainer>
      )}
    </div>
  );
};
