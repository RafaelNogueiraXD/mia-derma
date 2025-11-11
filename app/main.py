from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routers import (
    usuarios, medicos, analises, 
    agendamentos, enderecos, convenios, 
    notificacoes
)

# Criar tabelas no banco de dados
Base.metadata.create_all(bind=engine)

# Criar aplicação FastAPI
app = FastAPI(
    title="MIA Derma API",
    description="Sistema MIA Derma - API para análise dermatológica",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(usuarios.router)
app.include_router(medicos.router)
app.include_router(analises.router)
app.include_router(agendamentos.router)
app.include_router(enderecos.router)
app.include_router(convenios.router)
app.include_router(notificacoes.router)


@app.get("/", tags=["Root"])
def root():
    """Endpoint raiz da API"""
    return {
        "message": "Bem-vindo à API MIA Derma",
        "version": "0.1.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Verificar status da API"""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
