import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import routers
from .api import analyze, readme, architecture, score

app = FastAPI(
    title="Project Lens API",
    description="Intelligent codebase analysis, documentation generator, and scorer.",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(analyze.router)
app.include_router(readme.router)
app.include_router(architecture.router)
app.include_router(score.router)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to Project Lens API!",
        "docs_url": "/docs",
        "status": "healthy"
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "0.0.0.0")
    uvicorn.run("main:app", host=host, port=port, reload=True)
