from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.post("/", response_model=schemas.TaskRead)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):
    project = db.query(models.Project).filter(
        models.Project.id == task.project_id
    ).first()

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    assigner = db.query(models.User).filter(
        models.User.id == task.assigned_by
    ).first()

    assignee = db.query(models.User).filter(
        models.User.id == task.assigned_to
    ).first()

    if not assigner or not assignee:
        raise HTTPException(status_code=404, detail="User not found")

    # collect users already associated with the project
    allowed_user_ids = {project.created_by}

    existing_tasks = db.query(models.Task).filter(
        models.Task.project_id == task.project_id
    ).all()

    for t in existing_tasks:
        allowed_user_ids.add(t.assigned_by)
        allowed_user_ids.add(t.assigned_to)

    # check assigner
    if task.assigned_by not in allowed_user_ids:
        raise HTTPException(
            status_code=403,
            detail="Assigner is not part of this project"
        )
    
    #level-based permission check
    if assigner.level < assignee.level:
        raise HTTPException(
            status_code=403,
            detail="Cannot assign task to a higher-level user"
        )

    new_task = models.Task(
        title=task.title,
        deadline=task.deadline,
        project_id=task.project_id,
        assigned_by=task.assigned_by,
        assigned_to=task.assigned_to
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@router.get("/", response_model=list[schemas.TaskRead])
def get_tasks(db: Session = Depends(get_db)):
    return db.query(models.Task).all()

@router.get("/search", response_model=list[schemas.TaskRead])
def search_tasks(
    title: str | None = None,
    id: int | None = None,
    project_id: int | None = None,
    assigned_to: int | None = None,
    assigned_by: int | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Task)

    if title:
        query = query.filter(models.Task.title == title)

    if id:
        query = query.filter(models.Task.id == id)

    if project_id:
        query = query.filter(models.Task.project_id == project_id)

    if assigned_by:
            query = query.filter(models.Task.assigned_by == assigned_by)

    if assigned_to:
        query = query.filter(models.Task.assigned_to == assigned_to)

    
    tasks = query.all()
    return tasks