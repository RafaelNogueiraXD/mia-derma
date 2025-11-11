# 🚀 Guia Rápido - MIA Derma

## Instalação e Execução

### 1. Instalar dependências
```bash
poetry install
```

### 2. Executar o servidor
```bash
poetry run task run
```

O servidor estará disponível em: **http://localhost:8000**

### 3. Acessar a documentação Swagger
Abra no navegador: **http://localhost:8000/docs**

## Comandos Úteis

| Comando | Descrição |
|---------|-----------|
| `poetry run task run` | Inicia o servidor em modo desenvolvimento |
| `poetry run task test` | Executa todos os testes |
| `poetry run task test-cov` | Executa testes com relatório de cobertura |
| `poetry run task lint` | Verifica o código com linter |
| `poetry run task format` | Formata o código automaticamente |

## Primeiro Uso

### 1. Criar um usuário
Acesse o Swagger em http://localhost:8000/docs e execute:

```json
POST /usuarios/
{
  "nome": "João Silva",
  "email": "joao@example.com",
  "senha": "senha123"
}
```

### 2. Criar uma análise
```json
POST /analises/
{
  "usuario_id": 1,
  "imagem": "path/to/image.jpg",
  "resultadoIA": "Possível dermatite"
}
```

### 3. Listar análises do usuário
```
GET /analises/usuario/1
```

## Estrutura das Rotas

- **`/usuarios`** - Gerenciamento de usuários
- **`/medicos`** - Gerenciamento de médicos
- **`/analises`** - Análises dermatológicas
- **`/agendamentos`** - Agendamentos de consultas
- **`/enderecos`** - Endereços dos usuários
- **`/convenios`** - Convênios médicos
- **`/notificacoes`** - Notificações do sistema

## Testando a API

### Via Swagger (Recomendado)
1. Acesse http://localhost:8000/docs
2. Explore e teste os endpoints interativamente
3. Veja os schemas de requisição e resposta

### Via Terminal (curl)
```bash
# Criar usuário
curl -X POST "http://localhost:8000/usuarios/" \
  -H "Content-Type: application/json" \
  -d '{"nome": "João Silva", "email": "joao@example.com", "senha": "senha123"}'

# Listar usuários
curl http://localhost:8000/usuarios/
```

### Via Testes Automatizados
```bash
poetry run task test
```

## Banco de Dados

O projeto usa SQLite e o banco é criado automaticamente em `mia_derma.db` na raiz do projeto.

Para resetar o banco de dados, basta deletar o arquivo `mia_derma.db` e reiniciar o servidor.

## Próximos Passos

- [ ] Implementar autenticação JWT
- [ ] Adicionar upload de imagens
- [ ] Integrar IA para análise de imagens
- [ ] Implementar sistema de permissões
- [ ] Adicionar testes de integração completos
- [ ] Configurar CI/CD

## Suporte

Para mais informações, consulte o [README.md](README.md) completo.
