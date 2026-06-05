import os
from typing import Dict, List

class LanguageDetector:
    # Extension to language mapping
    EXTENSION_MAPPING = {
        '.py': 'Python',
        '.js': 'JavaScript',
        '.ts': 'TypeScript',
        '.tsx': 'TypeScript React',
        '.jsx': 'JavaScript React',
        '.html': 'HTML',
        '.css': 'CSS',
        '.go': 'Go',
        '.rs': 'Rust',
        '.java': 'Java',
        '.cpp': 'C++',
        '.c': 'C',
        '.cs': 'C#',
        '.rb': 'Ruby',
        '.php': 'PHP',
        '.sh': 'Shell',
        '.yaml': 'YAML',
        '.yml': 'YAML',
        '.json': 'JSON',
        '.md': 'Markdown'
    }

    def detect_languages_from_files(self, file_paths: List[str]) -> Dict[str, int]:
        """Counts files per language based on extensions."""
        counts = {}
        for path in file_paths:
            ext = os.path.splitext(path)[1].lower()
            lang = self.EXTENSION_MAPPING.get(ext)
            if lang:
                counts[lang] = counts.get(lang, 0) + 1
        return counts
