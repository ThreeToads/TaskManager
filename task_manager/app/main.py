from fastapi import FastAPI

from task_manager.app import models, database
from task_manager.app.routes import tasks

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Task Manager API")

app.include_router(tasks.router)
