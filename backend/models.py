from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

project_collaborators = Table(
    "project_collaborators",
    Base.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    profile_image = Column(String)
    job_title = Column(String)

    projects = relationship("Project", secondary=project_collaborators, back_populates="collaborators")
    authored_cards = relationship("IdeaCard", back_populates="last_edited_by")
    chat_messages = relationship("ChatMessage", back_populates="user")

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    category = Column(String) # e.g., Sci-Fi, Noir, Fantasy
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    collaborators = relationship("User", secondary=project_collaborators, back_populates="projects")
    cards = relationship("IdeaCard", back_populates="project")
    connectors = relationship("Connector", back_populates="project")
    chat_messages = relationship("ChatMessage", back_populates="project")

class IdeaCard(Base):
    __tablename__ = "idea_cards"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    title = Column(String)
    content = Column(String)
    type = Column(String) # e.g., Act 1, Inciting Incident, Character Arc
    x = Column(Float)
    y = Column(Float)
    color = Column(String) # Tailwind color class or hex
    image_url = Column(String, nullable=True)
    last_edited_by_id = Column(Integer, ForeignKey("users.id"))
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    project = relationship("Project", back_populates="cards")
    last_edited_by = relationship("User", back_populates="authored_cards")

class Connector(Base):
    __tablename__ = "connectors"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    source_card_id = Column(Integer, ForeignKey("idea_cards.id"))
    target_card_id = Column(Integer, ForeignKey("idea_cards.id"))

    project = relationship("Project", back_populates="connectors")

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    content = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    project = relationship("Project", back_populates="chat_messages")
    user = relationship("User", back_populates="chat_messages")
