from fastapi import FastAPI
from app.database import engine, Base
from app.models import user, project, task  # importante
from app.routers import users_router, projects_router, tasks_router

app = FastAPI(title="Task Management API")


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

app.include_router(users_router)
app.include_router(projects_router)
app.include_router(tasks_router)

@app.get("/")
def root():
    return {"message": "Task Management API running"}
