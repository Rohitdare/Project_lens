from typing import Dict, Any, List

class DocumentationScorer:
    def score_documentation(self, repo_name: str, file_paths: List[str]) -> Dict[str, Any]:
        """Calculates a set of repository scores based on project files."""
        readability = 70
        documentation_coverage = 20
        structure_quality = 75

        has_readme = any("readme" in p.lower() for p in file_paths)
        has_license = any("license" in p.lower() for p in file_paths)
        has_contrib = any("contributing" in p.lower() for p in file_paths)
        has_docs_folder = any("docs/" in p or "docs\\" in p for p in file_paths)

        feedback = []

        if has_readme:
            readability += 15
            documentation_coverage += 30
        else:
            feedback.append("Missing README.md file.")

        if has_docs_folder:
            documentation_coverage += 30
            structure_quality += 15
        else:
            feedback.append("Missing a dedicated /docs directory.")

        if has_license:
            documentation_coverage += 10
        else:
            feedback.append("Missing LICENSE file.")

        if has_contrib:
            documentation_coverage += 10
            readability += 5
        else:
            feedback.append("Missing CONTRIBUTING.md file.")

        # Cap scores at 100
        readability = min(readability, 100)
        documentation_coverage = min(documentation_coverage, 100)
        structure_quality = min(structure_quality, 100)

        overall = int((readability + documentation_coverage + structure_quality) / 3)

        if overall >= 85:
            feedback.append("Excellent repository documentation and structure!")
        elif overall >= 60:
            feedback.append("Good start, but documentation structure can be improved.")
        else:
            feedback.append("Urgent improvements required for codebase documentation.")

        return {
            "repository_name": repo_name,
            "score": {
                "readability": readability,
                "documentation_coverage": documentation_coverage,
                "structure_quality": structure_quality,
                "overall": overall
            },
            "feedback": feedback
        }
