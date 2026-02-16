import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta

from app.main import app
from app.core.database import Base, get_db
from app.models.user import User
from app.models.settings import UserSettings
from app.models.debt import Debt, DebtType
from app.services.auth import AuthService

# Test database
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

@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as test_client:
        yield test_client
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def db_session():
    connection = engine.connect()
    transaction = connection.begin()
    session = TestingSessionLocal(bind=connection)
    
    yield session
    
    session.close()
    transaction.rollback()
    connection.close()

@pytest.fixture
def test_user(db_session):
    user = User(
        username="testuser",
        email="test@example.com",
        full_name="Test User",
        hashed_password=AuthService.get_password_hash("testpass123")
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    
    # Create settings
    settings = UserSettings(user_id=user.id)
    db_session.add(settings)
    db_session.commit()
    
    return user

@pytest.fixture
def test_debt(db_session, test_user):
    debt = Debt(
        user_id=test_user.id,
        debt_type=DebtType.OWED_TO,
        person_name="Ali",
        amount=100000,
        currency="UZS",
        description="Test debt",
        due_date=datetime.now() + timedelta(days=30)
    )
    db_session.add(debt)
    db_session.commit()
    db_session.refresh(debt)
    return debt

@pytest.fixture
def auth_headers(client, test_user):
    response = client.post(
        "/api/auth/login",
        data={"username": "testuser", "password": "testpass123"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}