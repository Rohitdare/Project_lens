from typing import Dict, Any, List
from .language_detector import LanguageDetector
from .framework_detector import FrameworkDetector

class RepositoryAnalyzer:
    def __init__(self):
        self.lang_detector = LanguageDetector()
        self.framework_detector = FrameworkDetector()

    def analyze_repository(self, repo_name: str, file_paths: List[str], file_contents: List[str] = None) -> Dict[str, Any]:
        """Performs full static analysis on the file listing."""
        lang_counts = self.lang_detector.detect_languages_from_files(file_paths)
        frameworks = self.framework_detector.detect_frameworks(file_paths, file_contents)

        # Basic statistics
        total_files = len(file_paths)
        primary_lang = "Unknown"
        if lang_counts:
            primary_lang = max(lang_counts, key=lang_counts.get)

        total_weight = sum(lang_counts.values()) or 1
        languages_breakdown = [
            {"language": lang, "percentage": round((count / total_weight) * 100, 2)}
            for lang, count in lang_counts.items()
        ]
        languages_breakdown.sort(key=lambda x: x["percentage"], reverse=True)

        # Simple LOC estimation
        estimated_loc = total_files * 150  # Dummy simple metric for demo

        structure_summary = f"Repository contains {total_files} files with a heavy footprint in {primary_lang}."
        if frameworks:
            structure_summary += f" Detected frameworks: {', '.join(frameworks)}."

        return {
            "repository_name": repo_name,
            "primary_language": primary_lang,
            "languages": languages_breakdown,
            "detected_frameworks": frameworks,
            "file_count": total_files,
            "estimated_loc": estimated_loc,
            "structure_summary": structure_summary
        }
