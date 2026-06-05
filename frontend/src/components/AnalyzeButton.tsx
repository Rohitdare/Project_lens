import React from 'react';
import { Sparkles } from 'lucide-react';
import { cn } from '../lib/utils';

interface AnalyzeButtonProps {
  onClick?: () => void;
  loading?: boolean;
  disabled?: boolean;
  type?: 'submit' | 'button';
}

export const AnalyzeButton: React.FC<AnalyzeButtonProps> = ({
  onClick,
  loading = false,
  disabled = false,
  type = 'submit',
}) => {
  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled || loading}
      className={cn(
        "flex items-center justify-center space-x-2 rounded-lg bg-blue-600 px-5 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-blue-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-600 disabled:cursor-not-allowed disabled:bg-slate-300 disabled:text-slate-500 dark:bg-blue-600 dark:hover:bg-blue-700 dark:disabled:bg-slate-800 dark:disabled:text-slate-600",
        "w-full sm:w-auto"
      )}
    >
      <Sparkles className="h-4.5 w-4.5" />
      <span>{loading ? "Analyzing..." : "Analyze Repository"}</span>
    </button>
  );
};
