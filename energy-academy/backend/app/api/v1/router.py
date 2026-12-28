"""Central API v1 router aggregating all domain routers."""

from fastapi import APIRouter

from app.api.v1 import (
    admin,
    ai_tutor,
    auth,
    calculators,
    certificates,
    courses,
    health,
    labs,
    research,
)

api_v1_router = APIRouter()
api_v1_router.include_router(health.router)
api_v1_router.include_router(auth.router)
api_v1_router.include_router(admin.router)
api_v1_router.include_router(courses.router)
api_v1_router.include_router(certificates.router)
api_v1_router.include_router(calculators.router)
api_v1_router.include_router(labs.router)
api_v1_router.include_router(ai_tutor.router)
api_v1_router.include_router(research.router)
