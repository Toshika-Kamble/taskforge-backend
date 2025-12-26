from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)
@router.post("/", response_model=schemas.ProjectRead)
def create_project(
    project: schemas.ProjectCreate,
    db: Session = Depends(get_db)
):
    creator = db.query(models.User).filter(
        models.User.id == project.created_by
    ).first()

    if not creator:
        raise HTTPException(status_code=404, detail="Creator not found")

    new_project = models.Project(
        name=project.name,
        created_by=project.created_by
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project

@router.get("/", response_model=list[schemas.ProjectRead])
def get_projects(db: Session = Depends(get_db)):
    return db.query(models.Project).all()

@router.get("/search", response_model=list[schemas.ProjectRead])
def search_projects(
    name: str | None = None,
    id: int | None = None,
    created_by: int | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Project)

    if name:
        query = query.filter(models.Project.name == name)

    if id:
        query = query.filter(models.Project.id == id)

    if created_by:
        query = query.filter(models.Project.created_by == created_by)
    projects = query.all()
    return projects