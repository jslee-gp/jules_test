from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from . import crud, models, schemas
from .database import engine, get_db

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Infinite Scenario Canvas API")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Infinite Scenario Canvas API"}

# Users
@app.get("/users/", response_model=List[schemas.User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = crud.get_users(db, skip=skip, limit=limit)
    return users

@app.get("/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)

# Projects
@app.get("/projects/", response_model=List[schemas.Project])
def read_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    projects = crud.get_projects(db, skip=skip, limit=limit)
    return projects

@app.get("/projects/{project_id}", response_model=schemas.ProjectDetail)
def read_project(project_id: int, db: Session = Depends(get_db)):
    db_project = crud.get_project(db, project_id=project_id)
    if db_project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return db_project

@app.post("/projects/", response_model=schemas.Project)
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    return crud.create_project(db=db, project=project)

@app.post("/projects/{project_id}/collaborators/{user_id}", response_model=schemas.Project)
def add_collaborator(project_id: int, user_id: int, db: Session = Depends(get_db)):
    db_project = crud.add_collaborator(db, project_id=project_id, user_id=user_id)
    if db_project is None:
        raise HTTPException(status_code=404, detail="Project or User not found")
    return db_project

# Idea Cards
@app.get("/projects/{project_id}/cards/", response_model=List[schemas.IdeaCard])
def read_project_cards(project_id: int, db: Session = Depends(get_db)):
    return crud.get_cards(db, project_id=project_id)

@app.post("/projects/{project_id}/cards/", response_model=schemas.IdeaCard)
def create_project_card(project_id: int, card: schemas.IdeaCardCreate, db: Session = Depends(get_db)):
    return crud.create_card(db=db, card=card, project_id=project_id)

# Connectors
@app.get("/projects/{project_id}/connectors/", response_model=List[schemas.Connector])
def read_project_connectors(project_id: int, db: Session = Depends(get_db)):
    return crud.get_connectors(db, project_id=project_id)

@app.post("/projects/{project_id}/connectors/", response_model=schemas.Connector)
def create_project_connector(project_id: int, connector: schemas.ConnectorCreate, db: Session = Depends(get_db)):
    return crud.create_connector(db=db, connector=connector, project_id=project_id)

# Chat Messages
@app.get("/projects/{project_id}/messages/", response_model=List[schemas.ChatMessage])
def read_project_messages(project_id: int, db: Session = Depends(get_db)):
    return crud.get_chat_messages(db, project_id=project_id)

@app.post("/projects/{project_id}/messages/", response_model=schemas.ChatMessage)
def create_project_message(project_id: int, message: schemas.ChatMessageCreate, db: Session = Depends(get_db)):
    return crud.create_chat_message(db=db, message=message, project_id=project_id)
