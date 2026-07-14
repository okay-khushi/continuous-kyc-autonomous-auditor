# SHARED FILE — coordinate changes with all workstreams before modifying.
#
# Each workstream registers its own sub-router here once routes exist.
# Placeholder only — no routes wired up yet.

from fastapi import APIRouter

api_router = APIRouter()

# Example (future):
# from app.cases.services.router import router as cases_router
# api_router.include_router(cases_router, prefix="/cases", tags=["cases"])
