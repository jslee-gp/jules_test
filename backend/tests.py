import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.database import Base, get_db
from backend.main import app

# Setup test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="module")
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)

def test_read_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Infinite Scenario Canvas API"}

def test_create_user(client):
    response = client.post("/users/", json={
        "name": "Test User",
        "email": "test@example.com"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Test User"
    assert data["email"] == "test@example.com"
    return data["id"]

def test_create_and_read_project(client):
    # Create
    response = client.post("/projects/", json={
        "title": "Test Project",
        "description": "Test Description",
        "category": "Test Category"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Project"
    project_id = data["id"]

    # Read all
    response = client.get("/projects/")
    assert response.status_code == 200
    assert any(p["id"] == project_id for p in response.json())

    # Read detail
    response = client.get(f"/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["title"] == "Test Project"

def test_create_card(client):
    # Create user first
    user_resp = client.post("/users/", json={"name": "Author", "email": "author@example.com"})
    user_id = user_resp.json()["id"]

    # Create project
    proj_resp = client.post("/projects/", json={"title": "P1", "description": "D1", "category": "C1"})
    project_id = proj_resp.json()["id"]

    # Create card
    response = client.post(f"/projects/{project_id}/cards/", json={
        "title": "Card 1",
        "content": "Content 1",
        "type": "Act 1",
        "x": 100,
        "y": 100,
        "color": "blue",
        "last_edited_by_id": user_id
    })
    assert response.status_code == 200
    assert response.json()["title"] == "Card 1"
