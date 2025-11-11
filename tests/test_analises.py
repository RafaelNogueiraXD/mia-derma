"""
Testes para rotas de análises dermatológicas
"""
import pytest


def test_criar_analise(client, sample_usuario):
    """Testar criação de análise"""
    # Criar usuário primeiro
    usuario_response = client.post("/usuarios/", json=sample_usuario)
    usuario_id = usuario_response.json()["id"]
    
    # Criar análise
    analise_data = {
        "usuario_id": usuario_id,
        "imagem": "path/to/image.jpg",
        "resultadoIA": "Possível dermatite"
    }
    response = client.post("/analises/", json=analise_data)
    assert response.status_code == 201
    data = response.json()
    assert data["usuario_id"] == usuario_id
    assert data["imagem"] == analise_data["imagem"]
    assert "id" in data
    assert "data_analise" in data


def test_listar_analises(client, sample_usuario):
    """Testar listagem de análises"""
    # Criar usuário e análise
    usuario_response = client.post("/usuarios/", json=sample_usuario)
    usuario_id = usuario_response.json()["id"]
    
    analise_data = {
        "usuario_id": usuario_id,
        "imagem": "path/to/image.jpg"
    }
    client.post("/analises/", json=analise_data)
    
    # Listar análises
    response = client.get("/analises/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1


def test_listar_analises_por_usuario(client, sample_usuario):
    """Testar listagem de análises de um usuário específico"""
    # Criar usuário
    usuario_response = client.post("/usuarios/", json=sample_usuario)
    usuario_id = usuario_response.json()["id"]
    
    # Criar múltiplas análises
    for i in range(3):
        analise_data = {
            "usuario_id": usuario_id,
            "imagem": f"path/to/image{i}.jpg"
        }
        client.post("/analises/", json=analise_data)
    
    # Listar análises do usuário
    response = client.get(f"/analises/usuario/{usuario_id}")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3
    assert all(a["usuario_id"] == usuario_id for a in data)
