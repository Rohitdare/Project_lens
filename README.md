# Project Lens

Project Lens is an intelligent codebase analysis and documentation generation tool. It detects frameworks, languages, and structure, and uses LLMs to generate high-quality readmes, architecture documentation, and repository scores.

## Structure

- **frontend/**: Modern web interface for visual exploration and interactions.
- **backend/**: FastAPI-based service powering code analysis, prompt management, and document generation.
- **docs/**: Project architecture and user documentation.

## Getting Started

### Prerequisites
- Docker & Docker Compose
- Node.js (for frontend local development)
- Python 3.10+ (for backend local development)

### Running with Docker Compose
```bash
docker-compose up --build
```
This will start both the backend API and the frontend client.
