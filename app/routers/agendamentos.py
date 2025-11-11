from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.models import Agendamento
from app.schemas import AgendamentoCreate, AgendamentoUpdate, AgendamentoResponse

router = APIRouter(prefix="/agendamentos", tags=["Agendamentos"])


@router.post("/", response_model=AgendamentoResponse, status_code=status.HTTP_201_CREATED)
def criar_agendamento(agendamento: AgendamentoCreate, db: Session = Depends(get_db)):
    """Criar novo agendamento"""
    novo_agendamento = Agendamento(**agendamento.model_dump())
    db.add(novo_agendamento)
    db.commit()
    db.refresh(novo_agendamento)
    return novo_agendamento


@router.get("/", response_model=List[AgendamentoResponse])
def listar_agendamentos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todos os agendamentos"""
    agendamentos = db.query(Agendamento).offset(skip).limit(limit).all()
    return agendamentos


@router.get("/{agendamento_id}", response_model=AgendamentoResponse)
def obter_agendamento(agendamento_id: int, db: Session = Depends(get_db)):
    """Obter agendamento por ID"""
    agendamento = db.query(Agendamento).filter(Agendamento.id == agendamento_id).first()
    if not agendamento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agendamento não encontrado"
        )
    return agendamento


@router.get("/usuario/{usuario_id}", response_model=List[AgendamentoResponse])
def listar_agendamentos_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Listar agendamentos de um usuário"""
    agendamentos = db.query(Agendamento).filter(Agendamento.usuario_id == usuario_id).all()
    return agendamentos


@router.get("/medico/{medico_id}", response_model=List[AgendamentoResponse])
def listar_agendamentos_medico(medico_id: int, db: Session = Depends(get_db)):
    """Listar agendamentos de um médico"""
    agendamentos = db.query(Agendamento).filter(Agendamento.medico_id == medico_id).all()
    return agendamentos


@router.put("/{agendamento_id}", response_model=AgendamentoResponse)
def atualizar_agendamento(agendamento_id: int, agendamento: AgendamentoUpdate, db: Session = Depends(get_db)):
    """Atualizar agendamento"""
    db_agendamento = db.query(Agendamento).filter(Agendamento.id == agendamento_id).first()
    if not db_agendamento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agendamento não encontrado"
        )
    
    for key, value in agendamento.model_dump(exclude_unset=True).items():
        setattr(db_agendamento, key, value)
    
    db.commit()
    db.refresh(db_agendamento)
    return db_agendamento


@router.delete("/{agendamento_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_agendamento(agendamento_id: int, db: Session = Depends(get_db)):
    """Deletar agendamento"""
    agendamento = db.query(Agendamento).filter(Agendamento.id == agendamento_id).first()
    if not agendamento:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Agendamento não encontrado"
        )
    
    db.delete(agendamento)
    db.commit()
    return None
