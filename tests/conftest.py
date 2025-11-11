import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database.database import Base, get_db

# Criar banco de dados em memória para testes
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    """Fixture que cria um cliente de teste"""
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def sample_usuario():
    """Fixture com dados de exemplo de usuário"""
    return {
        "nome": "João Silva",
        "email": "joao@example.com",
        "senha": "senha123"
    }


@pytest.fixture
def sample_medico():
    """Fixture com dados de exemplo de médico"""
    return {
        "nome": "Dra. Maria Santos",
        "email": "maria@example.com",
        "senha": "senha123",
        "especialidade": "Dermatologia",
        "CRM": "12345-SP"
    }
