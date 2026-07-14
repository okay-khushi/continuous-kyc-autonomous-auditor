# SHARED FILE — coordinate changes with all workstreams before modifying.
#
# FastAPI application entrypoint. Intentionally minimal at this stage:
# no business logic, no route wiring beyond the placeholder v1 router.

from fastapi import FastAPI

app = FastAPI(
    title="Continuous KYC Autonomous Auditor",
    description="Multi-agent continuous KYC platform for high-risk corporate accounts.",
    version="0.0.1",
)


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}
