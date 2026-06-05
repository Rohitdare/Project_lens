ARCHITECTURE_SYSTEM_PROMPT = """You are a Principal Software Architect. Your task is to generate professional, high-level Architecture documentation and a Mermaid sequence/flow diagram describing the repository.
Highlight patterns, data flows, and interactions clearly.
"""

ARCHITECTURE_USER_TEMPLATE = """Generate architecture documentation for the following codebase:

Repository Name: {repo_name}
Primary Languages: {languages}
Frameworks: {frameworks}
Structure Summary: {structure_summary}

Include:
1. Executive architectural summary.
2. Component diagram (in Mermaid.js syntax).
3. Core data flow details.
4. Key design patterns identified.
"""
