from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.models import Notificacao
from app.schemas import NotificacaoCreate, NotificacaoUpdate, NotificacaoResponse

router = APIRouter(prefix="/notificacoes", tags=["Notificações"])


@router.post("/", response_model=NotificacaoResponse, status_code=status.HTTP_201_CREATED)
def criar_notificacao(notificacao: NotificacaoCreate, db: Session = Depends(get_db)):
    """Criar nova notificação"""
    nova_notificacao = Notificacao(**notificacao.model_dump())
    db.add(nova_notificacao)
    db.commit()
    db.refresh(nova_notificacao)
    return nova_notificacao


@router.get("/", response_model=List[NotificacaoResponse])
def listar_notificacoes(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todas as notificações"""
    notificacoes = db.query(Notificacao).offset(skip).limit(limit).all()
    return notificacoes


@router.get("/{notificacao_id}", response_model=NotificacaoResponse)
def obter_notificacao(notificacao_id: int, db: Session = Depends(get_db)):
    """Obter notificação por ID"""
    notificacao = db.query(Notificacao).filter(Notificacao.id == notificacao_id).first()
    if not notificacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notificação não encontrada"
        )
    return notificacao


@router.get("/usuario/{usuario_id}", response_model=List[NotificacaoResponse])
def listar_notificacoes_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Listar notificações de um usuário"""
    notificacoes = db.query(Notificacao).filter(Notificacao.usuario_id == usuario_id).all()
    return notificacoes


@router.put("/{notificacao_id}", response_model=NotificacaoResponse)
def atualizar_notificacao(notificacao_id: int, notificacao: NotificacaoUpdate, db: Session = Depends(get_db)):
    """Atualizar notificação"""
    db_notificacao = db.query(Notificacao).filter(Notificacao.id == notificacao_id).first()
    if not db_notificacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notificação não encontrada"
        )
    
    for key, value in notificacao.model_dump(exclude_unset=True).items():
        setattr(db_notificacao, key, value)
    
    db.commit()
    db.refresh(db_notificacao)
    return db_notificacao


@router.delete("/{notificacao_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_notificacao(notificacao_id: int, db: Session = Depends(get_db)):
    """Deletar notificação"""
    notificacao = db.query(Notificacao).filter(Notificacao.id == notificacao_id).first()
    if not notificacao:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notificação não encontrada"
        )
    
    db.delete(notificacao)
    db.commit()
    return None
