# Routers
from app.routers.usuarios import router as usuarios_router
from app.routers.medicos import router as medicos_router
from app.routers.analises import router as analises_router
from app.routers.agendamentos import router as agendamentos_router
from app.routers.enderecos import router as enderecos_router
from app.routers.convenios import router as convenios_router
from app.routers.notificacoes import router as notificacoes_router

__all__ = [
    "usuarios_router",
    "medicos_router",
    "analises_router",
    "agendamentos_router",
    "enderecos_router",
    "convenios_router",
    "notificacoes_router",
]
