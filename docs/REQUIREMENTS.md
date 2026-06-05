# Technical Requirements Document - Project Lens

## 1. System Requirements
- **Backend Runtime**: Python 3.10+
- **Frontend Runtime**: Node.js 18+ (for local development)
- **Containerization**: Docker Compose v3.8+

## 2. API Specifications
- **HTTP Methods**: POST for all analysis, documentation, and scoring services.
- **Payload Schema**: Strict Pydantic-validated payloads.
- **Latency Target**: Less than 3 seconds for repository analysis.

## 3. Frontend Specifications
- **UI library**: React (v18+) & TypeScript
- **Styling**: Tailwind CSS & shadcn/ui framework styles.
- **Build tool**: Vite (v5+)

## 4. Dependencies & Security
- All sensitive variables (e.g. `OPENAI_API_KEY`, `GITHUB_TOKEN`) must reside in root environment configurations (`.env`) and never be hardcoded in the codebase.
