# MIA Derma - Sistema de Análise Dermatológica

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.121.1-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

Sistema MIA Derma - API REST para análise dermatológica com inteligência artificial.

## 📋 Índice

- [Características](#características)
- [Tecnologias](#tecnologias)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Instalação](#instalação)
- [Uso](#uso)
- [Endpoints da API](#endpoints-da-api)
- [Testes](#testes)
- [Desenvolvimento](#desenvolvimento)

## ✨ Características

- ✅ API RESTful completa com FastAPI
- ✅ Documentação automática com Swagger/OpenAPI
- ✅ Banco de dados SQLite com SQLAlchemy ORM
- ✅ Validação de dados com Pydantic
- ✅ Testes automatizados com Pytest
- ✅ Gerenciamento de tarefas com Taskipy
- ✅ Gerenciamento de dependências com Poetry
- ✅ Suporte a CORS
- ✅ Sistema completo de gestão de usuários, médicos e análises

## 🚀 Tecnologias

- **[Python 3.10+](https://www.python.org/)** - Linguagem de programação
- **[FastAPI](https://fastapi.tiangolo.com/)** - Framework web moderno e rápido
- **[SQLAlchemy](https://www.sqlalchemy.org/)** - ORM para banco de dados
- **[Pydantic](https://pydantic-docs.helpmanual.io/)** - Validação de dados
- **[Poetry](https://python-poetry.org/)** - Gerenciador de dependências
- **[Pytest](https://pytest.org/)** - Framework de testes
- **[Taskipy](https://github.com/taskipy/taskipy)** - Gerenciador de tarefas
- **[Uvicorn](https://www.uvicorn.org/)** - Servidor ASGI

## 📁 Estrutura do Projeto

```
mia-derma/
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicação principal FastAPI
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py      # Configuração do banco de dados
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py        # Modelos SQLAlchemy
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── schemas.py       # Schemas Pydantic
│   └── routers/
│       ├── __init__.py
│       ├── usuarios.py      # Rotas de usuários
│       ├── medicos.py       # Rotas de médicos
│       ├── analises.py      # Rotas de análises
│       ├── agendamentos.py  # Rotas de agendamentos
│       ├── enderecos.py     # Rotas de endereços
│       ├── convenios.py     # Rotas de convênios
│       └── notificacoes.py  # Rotas de notificações
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Configuração dos testes
│   ├── test_usuarios.py     # Testes de usuários
│   ├── test_medicos.py      # Testes de médicos
│   └── test_analises.py     # Testes de análises
├── pyproject.toml           # Configuração Poetry e dependências
├── README.md
└── mia_derma.db            # Banco de dados SQLite (gerado automaticamente)
```

## 🔧 Instalação

### Pré-requisitos

- Python 3.10 ou superior
- Poetry (gerenciador de dependências)

### Instalar Poetry (se não tiver)

```bash
# Windows (PowerShell)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -

# Linux/macOS
curl -sSL https://install.python-poetry.org | python3 -
```

### Clonar e configurar o projeto

```bash
# Navegar até o diretório do projeto
cd mia-derma

# Instalar dependências
poetry install

# Ativar o ambiente virtual
poetry shell
```

## 🎯 Uso

### Executar o servidor

```bash
# Usando Taskipy (recomendado)
poetry run task run

# Ou diretamente com Uvicorn
poetry run uvicorn app.main:app --reload
```

O servidor estará disponível em: `http://localhost:8000`

### Acessar a documentação

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 Endpoints da API

### Root
- `GET /` - Informações da API
- `GET /health` - Health check

### Usuários
- `POST /usuarios/` - Criar usuário
- `GET /usuarios/` - Listar usuários
- `GET /usuarios/{id}` - Obter usuário
- `PUT /usuarios/{id}` - Atualizar usuário
- `DELETE /usuarios/{id}` - Deletar usuário

### Médicos
- `POST /medicos/` - Criar médico
- `GET /medicos/` - Listar médicos
- `GET /medicos/{id}` - Obter médico
- `PUT /medicos/{id}` - Atualizar médico
- `DELETE /medicos/{id}` - Deletar médico

### Análises
- `POST /analises/` - Criar análise
- `GET /analises/` - Listar análises
- `GET /analises/{id}` - Obter análise
- `GET /analises/usuario/{usuario_id}` - Listar análises por usuário
- `PUT /analises/{id}` - Atualizar análise
- `DELETE /analises/{id}` - Deletar análise

### Agendamentos
- `POST /agendamentos/` - Criar agendamento
- `GET /agendamentos/` - Listar agendamentos
- `GET /agendamentos/{id}` - Obter agendamento
- `GET /agendamentos/usuario/{usuario_id}` - Listar por usuário
- `GET /agendamentos/medico/{medico_id}` - Listar por médico
- `PUT /agendamentos/{id}` - Atualizar agendamento
- `DELETE /agendamentos/{id}` - Deletar agendamento

### Endereços
- `POST /enderecos/` - Criar endereço
- `GET /enderecos/` - Listar endereços
- `GET /enderecos/{id}` - Obter endereço
- `GET /enderecos/usuario/{usuario_id}` - Listar por usuário
- `PUT /enderecos/{id}` - Atualizar endereço
- `DELETE /enderecos/{id}` - Deletar endereço

### Convênios
- `POST /convenios/` - Criar convênio
- `GET /convenios/` - Listar convênios
- `GET /convenios/{id}` - Obter convênio
- `PUT /convenios/{id}` - Atualizar convênio
- `DELETE /convenios/{id}` - Deletar convênio

### Notificações
- `POST /notificacoes/` - Criar notificação
- `GET /notificacoes/` - Listar notificações
- `GET /notificacoes/{id}` - Obter notificação
- `GET /notificacoes/usuario/{usuario_id}` - Listar por usuário
- `PUT /notificacoes/{id}` - Atualizar notificação
- `DELETE /notificacoes/{id}` - Deletar notificação

## 🧪 Testes

### Executar todos os testes

```bash
# Com Taskipy
poetry run task test

# Com pytest diretamente
poetry run pytest -v
```

### Executar testes com cobertura

```bash
poetry run task test-cov
```

### Executar testes específicos

```bash
# Testar apenas usuários
poetry run pytest tests/test_usuarios.py -v

# Testar apenas médicos
poetry run pytest tests/test_medicos.py -v

# Testar apenas análises
poetry run pytest tests/test_analises.py -v
```

## 🛠️ Desenvolvimento

### Comandos disponíveis (Taskipy)

```bash
# Executar servidor em modo desenvolvimento
poetry run task run

# Executar testes
poetry run task test

# Executar testes com cobertura
poetry run task test-cov

# Verificar código com linter
poetry run task lint

# Formatar código
poetry run task format

# Verificar formatação
poetry run task format-check
```

### Adicionar nova dependência

```bash
# Dependência de produção
poetry add nome-do-pacote

# Dependência de desenvolvimento
poetry add --group dev nome-do-pacote
```

### Estrutura do Banco de Dados

O sistema utiliza as seguintes entidades principais:

- **Usuario**: Dados básicos dos usuários do sistema
- **Medico**: Herda de Usuario, adiciona especialidade e CRM
- **Endereco**: Endereços dos usuários
- **Convenio**: Convênios médicos aceitos
- **Analise**: Análises dermatológicas realizadas
- **Historico**: Histórico de análises
- **Relatorio**: Relatórios gerados
- **Agendamento**: Consultas agendadas
- **Notificacao**: Notificações para usuários

## 📝 Exemplo de Uso

### Criar um usuário

```bash
curl -X POST "http://localhost:8000/usuarios/" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "João Silva",
    "email": "joao@example.com",
    "senha": "senha123"
  }'
```

### Criar uma análise

```bash
curl -X POST "http://localhost:8000/analises/" \
  -H "Content-Type: application/json" \
  -d '{
    "usuario_id": 1,
    "imagem": "path/to/image.jpg",
    "resultadoIA": "Possível dermatite"
  }'
```

## 📄 Licença

Este projeto está sob a licença MIT.

## 👥 Autor

RaFa

---

**Nota**: Este é um projeto inicial sem autenticação. A proteção de rotas será implementada em versões futuras.
