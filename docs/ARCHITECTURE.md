# Architecture Design Document - Project Lens

## 1. System Topology
The application follows a standard decoupled Client-Server architecture:

```
[ Frontend (React/Vite) ] <--- HTTP API ---> [ Backend (FastAPI) ]
           |                                         |
    (Port 3000)                               (Port 8000)
                                                     |
                                            [ GitHub / LLM APIs ]
```

## 2. Backend Module Structure
- **app/api/**: Declares APIRouters for `/analyze`, `/readme`, `/architecture`, and `/score`.
- **app/analyzers/**: Inspects repository file names and file contents to resolve language ratios and active frameworks.
- **app/generators/**: Forms custom prompts and requests LLM completions.
- **app/services/**: External client interactions (`github_service`, `llm_service`).
- **app/schemas/**: Input/Output validation layers using Pydantic.

## 3. Frontend Architecture
- **app/**: Configures global CSS styles, routers, and the root `App` container.
- **components/**: Functional page container, navbar, input elements, and feedback screens.
- **services/**: Fetches api payloads from the backend.
- **types/**: Declares TypeScript interface layouts.

## 4. Docker Deployment
- **docker-compose.yml** links both components under a shared virtual network. Frontend is exposed on port 3000, backend is exposed on port 8000.
