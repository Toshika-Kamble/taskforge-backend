from fastapi import FastAPI

from .database import engine
from .models import Base
from .routes import users
from .routes import projects
from .routes import tasks


app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(users.router)
app.include_router(projects.router)
app.include_router(tasks.router)

@app.get("/")
def health_check():
    return {"status": "ok"}

