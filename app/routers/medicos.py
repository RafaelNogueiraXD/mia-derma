from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.models import Medico, Usuario
from app.schemas import MedicoCreate, MedicoUpdate, MedicoResponse

router = APIRouter(prefix="/medicos", tags=["Médicos"])


@router.post("/", response_model=MedicoResponse, status_code=status.HTTP_201_CREATED)
def criar_medico(medico: MedicoCreate, db: Session = Depends(get_db)):
    """Criar novo médico"""
    # Verificar se email já existe
    db_usuario = db.query(Usuario).filter(Usuario.email == medico.email).first()
    if db_usuario:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já cadastrado"
        )
    
    # Verificar se CRM já existe
    db_medico = db.query(Medico).filter(Medico.CRM == medico.CRM).first()
    if db_medico:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CRM já cadastrado"
        )
    
    # Criar médico
    novo_medico = Medico(**medico.model_dump())
    db.add(novo_medico)
    db.commit()
    db.refresh(novo_medico)
    return novo_medico


@router.get("/", response_model=List[MedicoResponse])
def listar_medicos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todos os médicos"""
    medicos = db.query(Medico).offset(skip).limit(limit).all()
    return medicos


@router.get("/{medico_id}", response_model=MedicoResponse)
def obter_medico(medico_id: int, db: Session = Depends(get_db)):
    """Obter médico por ID"""
    medico = db.query(Medico).filter(Medico.id == medico_id).first()
    if not medico:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Médico não encontrado"
        )
    return medico


@router.put("/{medico_id}", response_model=MedicoResponse)
def atualizar_medico(medico_id: int, medico: MedicoUpdate, db: Session = Depends(get_db)):
    """Atualizar médico"""
    db_medico = db.query(Medico).filter(Medico.id == medico_id).first()
    if not db_medico:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Médico não encontrado"
        )
    
    # Atualizar campos
    for key, value in medico.model_dump(exclude_unset=True).items():
        setattr(db_medico, key, value)
    
    db.commit()
    db.refresh(db_medico)
    return db_medico


@router.delete("/{medico_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_medico(medico_id: int, db: Session = Depends(get_db)):
    """Deletar médico"""
    medico = db.query(Medico).filter(Medico.id == medico_id).first()
    if not medico:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Médico não encontrado"
        )
    
    db.delete(medico)
    db.commit()
    return None
