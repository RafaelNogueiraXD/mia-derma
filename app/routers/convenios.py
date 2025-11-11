from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.models import Convenio
from app.schemas import ConvenioCreate, ConvenioUpdate, ConvenioResponse

router = APIRouter(prefix="/convenios", tags=["Convênios"])


@router.post("/", response_model=ConvenioResponse, status_code=status.HTTP_201_CREATED)
def criar_convenio(convenio: ConvenioCreate, db: Session = Depends(get_db)):
    """Criar novo convênio"""
    novo_convenio = Convenio(**convenio.model_dump())
    db.add(novo_convenio)
    db.commit()
    db.refresh(novo_convenio)
    return novo_convenio


@router.get("/", response_model=List[ConvenioResponse])
def listar_convenios(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todos os convênios"""
    convenios = db.query(Convenio).offset(skip).limit(limit).all()
    return convenios


@router.get("/{convenio_id}", response_model=ConvenioResponse)
def obter_convenio(convenio_id: int, db: Session = Depends(get_db)):
    """Obter convênio por ID"""
    convenio = db.query(Convenio).filter(Convenio.id == convenio_id).first()
    if not convenio:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Convênio não encontrado"
        )
    return convenio


@router.put("/{convenio_id}", response_model=ConvenioResponse)
def atualizar_convenio(convenio_id: int, convenio: ConvenioUpdate, db: Session = Depends(get_db)):
    """Atualizar convênio"""
    db_convenio = db.query(Convenio).filter(Convenio.id == convenio_id).first()
    if not db_convenio:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Convênio não encontrado"
        )
    
    for key, value in convenio.model_dump(exclude_unset=True).items():
        setattr(db_convenio, key, value)
    
    db.commit()
    db.refresh(db_convenio)
    return db_convenio


@router.delete("/{convenio_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_convenio(convenio_id: int, db: Session = Depends(get_db)):
    """Deletar convênio"""
    convenio = db.query(Convenio).filter(Convenio.id == convenio_id).first()
    if not convenio:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Convênio não encontrado"
        )
    
    db.delete(convenio)
    db.commit()
    return None
