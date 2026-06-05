import React from 'react';

export const LoadingSpinner: React.FC = () => {
  return (
    <div className="flex flex-col items-center justify-center space-y-4 py-12">
      <div className="relative flex h-12 w-12 items-center justify-center">
        <div className="absolute h-full w-full rounded-full border-4 border-slate-200 dark:border-slate-800"></div>
        <div className="absolute h-full w-full animate-spin rounded-full border-4 border-t-blue-600 dark:border-t-blue-500"></div>
      </div>
      <p className="text-sm font-medium text-slate-500 dark:text-slate-400">
        Scanning codebase structure and analyzing patterns...
      </p>
    </div>
  );
};
