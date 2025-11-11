import pytest


def test_criar_medico(client, sample_medico):
    """Testar criação de médico"""
    response = client.post("/medicos/", json=sample_medico)
    assert response.status_code == 201
    data = response.json()
    assert data["nome"] == sample_medico["nome"]
    assert data["email"] == sample_medico["email"]
    assert data["especialidade"] == sample_medico["especialidade"]
    assert data["CRM"] == sample_medico["CRM"]
    assert "id" in data


def test_criar_medico_crm_duplicado(client, sample_medico):
    """Testar criação de médico com CRM duplicado"""
    # Criar primeiro médico
    client.post("/medicos/", json=sample_medico)
    
    # Tentar criar segundo médico com mesmo CRM
    medico2 = sample_medico.copy()
    medico2["email"] = "outro@example.com"
    response = client.post("/medicos/", json=medico2)
    assert response.status_code == 400
    assert "CRM já cadastrado" in response.json()["detail"]


def test_listar_medicos(client, sample_medico):
    """Testar listagem de médicos"""
    # Criar médico
    client.post("/medicos/", json=sample_medico)
    
    # Listar médicos
    response = client.get("/medicos/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["CRM"] == sample_medico["CRM"]


def test_obter_medico(client, sample_medico):
    """Testar obtenção de médico por ID"""
    # Criar médico
    create_response = client.post("/medicos/", json=sample_medico)
    medico_id = create_response.json()["id"]
    
    # Obter médico
    response = client.get(f"/medicos/{medico_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == medico_id
    assert data["CRM"] == sample_medico["CRM"]


def test_atualizar_medico(client, sample_medico):
    """Testar atualização de médico"""
    # Criar médico
    create_response = client.post("/medicos/", json=sample_medico)
    medico_id = create_response.json()["id"]
    
    # Atualizar médico
    update_data = {"especialidade": "Dermatologia Clínica"}
    response = client.put(f"/medicos/{medico_id}", json=update_data)
    assert response.status_code == 200
    data = response.json()
    assert data["especialidade"] == update_data["especialidade"]


def test_deletar_medico(client, sample_medico):
    """Testar exclusão de médico"""
    # Criar médico
    create_response = client.post("/medicos/", json=sample_medico)
    medico_id = create_response.json()["id"]
    
    # Deletar médico
    response = client.delete(f"/medicos/{medico_id}")
    assert response.status_code == 204
    
    # Verificar que médico foi deletado
    response = client.get(f"/medicos/{medico_id}")
    assert response.status_code == 404
