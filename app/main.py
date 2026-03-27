from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes_coins, routes_insights, routes_health
from app.database.init_db import init
from app.core.scheduler import scheduler, start_scheduler

app = FastAPI(title="MemePulse API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_health.router,   prefix="/api")
app.include_router(routes_coins.router,    prefix="/api")
app.include_router(routes_insights.router, prefix="/api")

@app.on_event("startup")
def startup():
    try:
        init()
        print("✅ DB ready")
    except Exception as e:
        print(f"DB init error: {e}")
    try:
        start_scheduler()
    except Exception as e:
        print(f"Scheduler error: {e}")

@app.on_event("shutdown")
def shutdown():
    scheduler.shutdown()
