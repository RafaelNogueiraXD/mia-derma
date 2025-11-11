import pytest


def test_root(client):
    """Testar endpoint raiz"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert data["message"] == "Bem-vindo à API MIA Derma"


def test_health_check(client):
    """Testar health check"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


def test_criar_usuario(client, sample_usuario):
    """Testar criação de usuário"""
    response = client.post("/usuarios/", json=sample_usuario)
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == sample_usuario["nome"]
    assert data["email"] == sample_usuario["email"]
    assert "id" in data
    assert "data_criacao" in data


def test_criar_usuario_email_duplicado(client, sample_usuario):
    """Testar criação de usuário com email duplicado"""
    # Criar primeiro usuário
    client.post("/usuarios/", json=sample_usuario)
    
    # Tentar criar segundo usuário com mesmo email
    response = client.post("/usuarios/", json=sample_usuario)
    assert response.status_code == 400
    assert "Email já cadastrado" in response.json()["detail"]


def test_listar_usuarios(client, sample_usuario):
    """Testar listagem de usuários"""
    # Criar usuário
    client.post("/usuarios/", json=sample_usuario)
    
    # Listar usuários
    response = client.get("/usuarios/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["email"] == sample_usuario["email"]


def test_obter_usuario(client, sample_usuario):
    """Testar obtenção de usuário por ID"""
    # Criar usuário
    create_response = client.post("/usuarios/", json=sample_usuario)
    usuario_id = create_response.json()["id"]
    
    # Obter usuário
    response = client.get(f"/usuarios/{usuario_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == usuario_id
    assert data["email"] == sample_usuario["email"]


def test_obter_usuario_inexistente(client):
    """Testar obtenção de usuário inexistente"""
    response = client.get("/usuarios/999")
    assert response.status_code == 404
    assert "não encontrado" in response.json()["detail"]


def test_atualizar_usuario(client, sample_usuario):
    """Testar atualização de usuário"""
    # Criar usuário
    create_response = client.post("/usuarios/", json=sample_usuario)
    usuario_id = create_response.json()["id"]
    
    # Atualizar usuário
    update_data = {"nome": "João Silva Atualizado"}
    response = client.put(f"/usuarios/{usuario_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["nome"] == update_data["nome"]
    assert data["email"] == sample_usuario["email"]


def test_deletar_usuario(client, sample_usuario):
    """Testar exclusão de usuário"""
    # Criar usuário
    create_response = client.post("/usuarios/", json=sample_usuario)
    usuario_id = create_response.json()["id"]
    
    # Deletar usuário
    response = client.delete(f"/usuarios/{usuario_id}")
    assert response.status_code == 204
    
    # Verificar que usuário foi deletado
    response = client.get(f"/usuarios/{usuario_id}")
    assert response.status_code == 404
