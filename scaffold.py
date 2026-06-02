# scaffold.py
#
# Run from project root:
#
# python scaffold.py
#
# Purpose:
# - Creates finalized project structure
# - Creates placeholder files only
# - Does NOT generate application code
# - Safe to rerun (does not overwrite existing files)

from pathlib import Path


ROOT = Path.cwd()


DIRECTORIES = [
    "frontend/static",
    "frontend/templates",
    "src",
    "vector_db",
    "data/documents",
]


FILES = {
    "app.py": """
# ==========================================================
# Application Entrypoint
#
# Responsibilities:
# - FastAPI application
# - Route definitions
# - Static asset serving
# - Template rendering
# - Startup lifecycle
#
# Planned endpoints:
# - GET /
# - POST /chat
# - POST /briefing
# - GET /health
# ==========================================================
""",
    "frontend/static/chat_interface.js": """
/*
==========================================================
Frontend Interaction Layer

Responsibilities:
- Capture user input
- Call backend endpoints
- Render responses
- Manage UI state

No backend logic.
==========================================================
*/
""",
    "frontend/static/style.css": """
/*
==========================================================
Frontend Styling

Responsibilities:
- Layout
- Components
- Responsive styling
==========================================================
*/
""",
    "frontend/templates/index.html": """
<!--
==========================================================
Frontend Template

Responsibilities:
- Main UI
- Chat container
- Briefing view
==========================================================
-->
""",
    "src/rag_pipeline.py": """
# ==========================================================
# RAG Pipeline
#
# Responsibilities:
# - Read documents from data/documents/
# - Chunk documents
# - Generate embeddings
# - Persist FAISS index into vector_db/
# - Load persisted FAISS
# - Retrieve chunks only
#
# Output:
# retrieved_chunks
#
# No agent logic.
# No synthesis.
# ==========================================================
""",
    "src/agent_with_tools.py": """
# ==========================================================
# Agent + Tools
#
# Responsibilities:
# - Agent orchestration
# - Tool registration
# - Prompt execution
# - Response synthesis
#
# Tools:
# - RAG
# - Database
# - Finance
# - External retrieval
#
# Final output:
# Answer generation
# ==========================================================
""",
    "src/schema.py": """
# ==========================================================
# Pydantic Schemas
#
# Responsibilities:
# - Request models
# - Response models
# - Shared contracts
#
# Examples:
# - ChatRequest
# - ChatResponse
# - BriefingRequest
# ==========================================================
""",
    "src/database_queries.py": """
# ==========================================================
# Database Queries
#
# Responsibilities:
# - SQL access
# - Portfolio retrieval
# - Structured data access
#
# No business logic.
# ==========================================================
""",
    "vector_db/index.faiss": """
FAISS INDEX PLACEHOLDER

Generated later by RAG pipeline.
""",
    "vector_db/docstore.pkl": """
DOCUMENT STORE PLACEHOLDER
""",
    "vector_db/metadata.pkl": """
METADATA PLACEHOLDER
""",
    "vector_db/index_version.json": """
{
  "status": "placeholder",
  "version": "0.0.0"
}
""",
    "data/portfolio.db": """
SQLITE DATABASE PLACEHOLDER
""",
    ".env": """
# ==========================================================
# Environment Variables
#
# Add secrets here later
# ==========================================================
""",
    "requirements.txt": """
# Python dependencies
# Populate later
""",
    "README.md": """
# Financial Analyst Agent

Project scaffold created.

Status:
Architecture only.
Implementation pending.
""",
}


def ensure_directory(path: Path):
    path.mkdir(parents=True, exist_ok=True)


def create_file(path: Path, content: str):

    if path.exists():
        print(f"SKIPPED  {path}")
        return

    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

    print(f"CREATED  {path}")


def main():

    print("\nCreating project scaffold...\n")

    for directory in DIRECTORIES:
        ensure_directory(ROOT / directory)

    for relative_path, content in FILES.items():
        create_file(
            ROOT / relative_path,
            content,
        )

    print("\nScaffold completed.\n")
    print("Review structure and placeholders before implementation.\n")


if __name__ == "__main__":
    main()