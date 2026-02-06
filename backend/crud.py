from sqlalchemy.orm import Session
from . import models, schemas

# User CRUD
def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Project CRUD
def get_projects(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Project).offset(skip).limit(limit).all()

def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(models.Project.id == project_id).first()

def create_project(db: Session, project: schemas.ProjectCreate):
    db_project = models.Project(**project.model_dump())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

# Idea Card CRUD
def get_cards(db: Session, project_id: int):
    return db.query(models.IdeaCard).filter(models.IdeaCard.project_id == project_id).all()

def create_card(db: Session, card: schemas.IdeaCardCreate, project_id: int):
    db_card = models.IdeaCard(**card.model_dump(), project_id=project_id)
    db.add(db_card)
    db.commit()
    db.refresh(db_card)
    return db_card

# Connector CRUD
def get_connectors(db: Session, project_id: int):
    return db.query(models.Connector).filter(models.Connector.project_id == project_id).all()

def create_connector(db: Session, connector: schemas.ConnectorCreate, project_id: int):
    db_connector = models.Connector(**connector.model_dump(), project_id=project_id)
    db.add(db_connector)
    db.commit()
    db.refresh(db_connector)
    return db_connector

# Chat Message CRUD
def get_chat_messages(db: Session, project_id: int):
    return db.query(models.ChatMessage).filter(models.ChatMessage.project_id == project_id).all()

def create_chat_message(db: Session, message: schemas.ChatMessageCreate, project_id: int):
    db_message = models.ChatMessage(**message.model_dump(), project_id=project_id)
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message

# Collaborator Management
def add_collaborator(db: Session, project_id: int, user_id: int):
    project = get_project(db, project_id)
    user = get_user(db, user_id)
    if project and user:
        if user not in project.collaborators:
            project.collaborators.append(user)
            db.commit()
    return project
