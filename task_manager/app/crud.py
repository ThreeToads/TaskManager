from sqlalchemy.orm import Session
from . import models, schemas
import uuid


def create_task(db: Session, task: schemas.TaskCreate):
    db_task = models.Task(title=task.title, description=task.description)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_task(db: Session, task_id: uuid.UUID):
    return db.query(models.Task).filter(models.Task.uuid == task_id).first()


def get_tasks(db: Session):
    return db.query(models.Task).all()


def update_task(db: Session, task_id: uuid.UUID, task: schemas.TaskUpdate):
    db_task = db.query(models.Task).filter(models.Task.uuid == task_id).first()
    if db_task:
        db_task.title = task.title
        db_task.description = task.description
        db_task.status = task.status
        db.commit()
        db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_id: uuid.UUID):
    db_task = db.query(models.Task).filter(models.Task.uuid == task_id).first()
    if db_task:
        db.delete(db_task)
        db.commit()
    return db_task
