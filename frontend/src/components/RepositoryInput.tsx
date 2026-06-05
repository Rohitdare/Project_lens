import React from 'react';
import { GitBranch } from 'lucide-react';

interface RepositoryInputProps {
  value: string;
  onChange: (value: string) => void;
  disabled?: boolean;
}

export const RepositoryInput: React.FC<RepositoryInputProps> = ({
  value,
  onChange,
  disabled = false,
}) => {
  return (
    <div className="relative w-full rounded-md shadow-sm">
      <div className="pointer-events-none absolute inset-y-0 left-0 flex items-center pl-3">
        <GitBranch className="h-5 w-5 text-slate-400" aria-hidden="true" />
      </div>
      <input
        type="url"
        name="repository-url"
        id="repository-url"
        className="block w-full rounded-lg border border-slate-300 bg-white py-3 pl-10 pr-3 text-slate-900 placeholder-slate-400 focus:border-blue-500 focus:outline-none focus:ring-1 focus:ring-blue-500 sm:text-sm dark:border-slate-800 dark:bg-slate-900 dark:text-slate-100 dark:placeholder-slate-500 dark:focus:border-blue-600 dark:focus:ring-blue-600"
        placeholder="https://github.com/username/repository"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        disabled={disabled}
        required
      />
    </div>
  );
};
