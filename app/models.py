from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base

#User model
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    level = Column(Integer, nullable=False, default=1)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    #relationship to Project (projects created by the user)
    projects_created = relationship("Project", back_populates="creator")

    #relationship to Task (tasks assigned to the user)
    tasks_assigned = relationship(
    "Task",
    foreign_keys="Task.assigned_to",
    back_populates="assignee"
    )

    #relationship to Task (tasks created by the user)
    tasks_created = relationship(
    "Task",
    foreign_keys="Task.assigned_by",
    back_populates="assigner"
    )



#Project model
class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    # relationship to User (creator)
    creator = relationship("User")

    # relationship to tasks (defined later)
    tasks = relationship("Task", back_populates="project")


#Task model
class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)

    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    deadline = Column(DateTime, nullable=True)

    status = Column(String, nullable=False, default="TODO")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    #relationships to Project and User (defined later)
    project = relationship("Project", back_populates="tasks")

    assignee = relationship(
        "User",
        foreign_keys=[assigned_to],
        back_populates="tasks_assigned"
    )

    assigner = relationship(
        "User",
        foreign_keys=[assigned_by],
        back_populates="tasks_created"
    )


