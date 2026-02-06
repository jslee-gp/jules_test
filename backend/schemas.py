from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List, Optional

# User Schemas
class UserBase(BaseModel):
    name: str
    email: str
    profile_image: Optional[str] = None
    job_title: Optional[str] = None

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# Chat Message Schemas
class ChatMessageBase(BaseModel):
    content: str

class ChatMessageCreate(ChatMessageBase):
    user_id: int

class ChatMessage(ChatMessageBase):
    id: int
    project_id: int
    user_id: int
    created_at: datetime
    user: User
    model_config = ConfigDict(from_attributes=True)

# Idea Card Schemas
class IdeaCardBase(BaseModel):
    title: str
    content: str
    type: str
    x: float
    y: float
    color: str
    image_url: Optional[str] = None

class IdeaCardCreate(IdeaCardBase):
    last_edited_by_id: int

class IdeaCard(IdeaCardBase):
    id: int
    project_id: int
    last_edited_by_id: int
    updated_at: datetime
    last_edited_by: User
    model_config = ConfigDict(from_attributes=True)

# Connector Schemas
class ConnectorBase(BaseModel):
    source_card_id: int
    target_card_id: int

class ConnectorCreate(ConnectorBase):
    pass

class Connector(ConnectorBase):
    id: int
    project_id: int
    model_config = ConfigDict(from_attributes=True)

# Project Schemas
class ProjectBase(BaseModel):
    title: str
    description: str
    category: str

class ProjectCreate(ProjectBase):
    pass

class Project(ProjectBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    collaborators: List[User] = []
    model_config = ConfigDict(from_attributes=True)

class ProjectDetail(Project):
    cards: List[IdeaCard] = []
    connectors: List[Connector] = []
    chat_messages: List[ChatMessage] = []
    model_config = ConfigDict(from_attributes=True)
