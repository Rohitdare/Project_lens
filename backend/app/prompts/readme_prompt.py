README_SYSTEM_PROMPT = """You are an expert technical writer and developer advocate. Your goal is to generate a beautiful, comprehensive, and premium README.md for a repository based on its analysis data and file structure.
Ensure it follows standard markdown, includes clear setup instructions, features lists, and is visually engaging using standard formatting.
"""

README_USER_TEMPLATE = """Generate a README.md for the following repository:

Repository Name: {repo_name}
Languages: {languages}
Frameworks Detected: {frameworks}
Structure Summary: {structure_summary}

Please include:
1. A descriptive title and project overview.
2. Installation and setup guidelines.
3. Feature overview.
4. Folder structure layout.
5. Contribution guide.
"""
