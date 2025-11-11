from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.models import Analise
from app.schemas import AnaliseCreate, AnaliseUpdate, AnaliseResponse

router = APIRouter(prefix="/analises", tags=["Análises"])


@router.post("/", response_model=AnaliseResponse, status_code=status.HTTP_201_CREATED)
def criar_analise(analise: AnaliseCreate, db: Session = Depends(get_db)):
    """Realizar nova análise"""
    nova_analise = Analise(**analise.model_dump())
    db.add(nova_analise)
    db.commit()
    db.refresh(nova_analise)
    return nova_analise


@router.get("/", response_model=List[AnaliseResponse])
def listar_analises(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todas as análises"""
    analises = db.query(Analise).offset(skip).limit(limit).all()
    return analises


@router.get("/{analise_id}", response_model=AnaliseResponse)
def obter_analise(analise_id: int, db: Session = Depends(get_db)):
    """Obter análise por ID"""
    analise = db.query(Analise).filter(Analise.id == analise_id).first()
    if not analise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Análise não encontrada"
        )
    return analise


@router.get("/usuario/{usuario_id}", response_model=List[AnaliseResponse])
def listar_analises_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Listar análises de um usuário"""
    analises = db.query(Analise).filter(Analise.usuario_id == usuario_id).all()
    return analises


@router.put("/{analise_id}", response_model=AnaliseResponse)
def atualizar_analise(analise_id: int, analise: AnaliseUpdate, db: Session = Depends(get_db)):
    """Atualizar análise"""
    db_analise = db.query(Analise).filter(Analise.id == analise_id).first()
    if not db_analise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Análise não encontrada"
        )
    
    for key, value in analise.model_dump(exclude_unset=True).items():
        setattr(db_analise, key, value)
    
    db.commit()
    db.refresh(db_analise)
    return db_analise


@router.delete("/{analise_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_analise(analise_id: int, db: Session = Depends(get_db)):
    """Deletar análise"""
    analise = db.query(Analise).filter(Analise.id == analise_id).first()
    if not analise:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Análise não encontrada"
        )
    
    db.delete(analise)
    db.commit()
    return None
