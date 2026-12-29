from fastapi import FastAPI

from relay.routes.health import router as health_router

app = FastAPI(title="relay-engine-api")

app.include_router(health_router)