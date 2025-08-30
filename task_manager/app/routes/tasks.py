from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from .. import crud, schemas, database

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(database.get_db)):
    return crud.create_task(db, task)


@router.get("/{task_id}", response_model=schemas.Task)
def read_task(task_id: UUID, db: Session = Depends(database.get_db)):
    db_task = crud.get_task(db, task_id)
    if not db_task:
        raise HTTPException(404, "Task not found")
    return db_task


@router.get("/", response_model=list[schemas.Task])
def read_tasks(db: Session = Depends(database.get_db)):
    return crud.get_tasks(db)


@router.put("/{task_id}", response_model=schemas.Task)
def update_task(task_id: UUID, task: schemas.TaskUpdate, db: Session = Depends(database.get_db)):
    db_task = crud.update_task(db, task_id, task)
    if not db_task:
        raise HTTPException(404, "Task not found")
    return db_task


@router.delete("/{task_id}")
def delete_task(task_id: UUID, db: Session = Depends(database.get_db)):
    db_task = crud.delete_task(db, task_id)
    if not db_task:
        raise HTTPException(404, "Task not found")
    return {"ok": True}
