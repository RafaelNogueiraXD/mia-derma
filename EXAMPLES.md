# Exemplos de Requisições API - MIA Derma

## Informações da API
GET http://localhost:8000/
GET http://localhost:8000/health

---

## Usuários

### Criar usuário
POST http://localhost:8000/usuarios/
Content-Type: application/json

{
  "nome": "João Silva",
  "email": "joao@example.com",
  "senha": "senha123"
}

### Listar usuários
GET http://localhost:8000/usuarios/

### Obter usuário por ID
GET http://localhost:8000/usuarios/1

### Atualizar usuário
PUT http://localhost:8000/usuarios/1
Content-Type: application/json

{
  "nome": "João Silva Atualizado"
}

### Deletar usuário
DELETE http://localhost:8000/usuarios/1

---

## Médicos

### Criar médico
POST http://localhost:8000/medicos/
Content-Type: application/json

{
  "nome": "Dra. Maria Santos",
  "email": "maria@example.com",
  "senha": "senha123",
  "especialidade": "Dermatologia",
  "CRM": "12345-SP"
}

### Listar médicos
GET http://localhost:8000/medicos/

### Obter médico por ID
GET http://localhost:8000/medicos/1

---

## Análises

### Criar análise
POST http://localhost:8000/analises/
Content-Type: application/json

{
  "usuario_id": 1,
  "imagem": "path/to/image.jpg",
  "resultadoIA": "Possível dermatite atópica"
}

### Listar análises
GET http://localhost:8000/analises/

### Listar análises de um usuário
GET http://localhost:8000/analises/usuario/1

---

## Agendamentos

### Criar agendamento
POST http://localhost:8000/agendamentos/
Content-Type: application/json

{
  "usuario_id": 1,
  "medico_id": 1,
  "data_consulta": "2024-12-15T14:00:00",
  "tipo_consulta": "Consulta dermatológica",
  "status": "agendado"
}

### Listar agendamentos
GET http://localhost:8000/agendamentos/

### Listar agendamentos por usuário
GET http://localhost:8000/agendamentos/usuario/1

### Listar agendamentos por médico
GET http://localhost:8000/agendamentos/medico/1

---

## Endereços

### Criar endereço
POST http://localhost:8000/enderecos/
Content-Type: application/json

{
  "usuario_id": 1,
  "cep": "01310-100",
  "logradouro": "Avenida Paulista",
  "numero": "1578",
  "complemento": "Apto 101",
  "bairro": "Bela Vista",
  "cidade": "São Paulo",
  "estado": "SP",
  "pais": "Brasil",
  "tipo": "residencial",
  "is_principal": true
}

### Listar endereços
GET http://localhost:8000/enderecos/

### Listar endereços de um usuário
GET http://localhost:8000/enderecos/usuario/1

---

## Convênios

### Criar convênio
POST http://localhost:8000/convenios/
Content-Type: application/json

{
  "nome": "Unimed",
  "codigo_ans": "323853",
  "telefone": "(11) 3456-7890",
  "email": "contato@unimed.com.br",
  "site": "https://www.unimed.com.br",
  "ativo": true
}

### Listar convênios
GET http://localhost:8000/convenios/

---

## Notificações

### Criar notificação
POST http://localhost:8000/notificacoes/
Content-Type: application/json

{
  "usuario_id": 1,
  "mensagem": "Sua consulta foi agendada com sucesso!",
  "lida": false
}

### Listar notificações
GET http://localhost:8000/notificacoes/

### Listar notificações de um usuário
GET http://localhost:8000/notificacoes/usuario/1

### Marcar notificação como lida
PUT http://localhost:8000/notificacoes/1
Content-Type: application/json

{
  "lida": true
}
