from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.models import Endereco
from app.schemas import EnderecoCreate, EnderecoUpdate, EnderecoResponse

router = APIRouter(prefix="/enderecos", tags=["Endereços"])


@router.post("/", response_model=EnderecoResponse, status_code=status.HTTP_201_CREATED)
def criar_endereco(endereco: EnderecoCreate, db: Session = Depends(get_db)):
    """Criar novo endereço"""
    novo_endereco = Endereco(**endereco.model_dump())
    db.add(novo_endereco)
    db.commit()
    db.refresh(novo_endereco)
    return novo_endereco


@router.get("/", response_model=List[EnderecoResponse])
def listar_enderecos(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Listar todos os endereços"""
    enderecos = db.query(Endereco).offset(skip).limit(limit).all()
    return enderecos


@router.get("/{endereco_id}", response_model=EnderecoResponse)
def obter_endereco(endereco_id: int, db: Session = Depends(get_db)):
    """Obter endereço por ID"""
    endereco = db.query(Endereco).filter(Endereco.id == endereco_id).first()
    if not endereco:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Endereço não encontrado"
        )
    return endereco


@router.get("/usuario/{usuario_id}", response_model=List[EnderecoResponse])
def listar_enderecos_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Listar endereços de um usuário"""
    enderecos = db.query(Endereco).filter(Endereco.usuario_id == usuario_id).all()
    return enderecos


@router.put("/{endereco_id}", response_model=EnderecoResponse)
def atualizar_endereco(endereco_id: int, endereco: EnderecoUpdate, db: Session = Depends(get_db)):
    """Atualizar endereço"""
    db_endereco = db.query(Endereco).filter(Endereco.id == endereco_id).first()
    if not db_endereco:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Endereço não encontrado"
        )
    
    for key, value in endereco.model_dump(exclude_unset=True).items():
        setattr(db_endereco, key, value)
    
    db.commit()
    db.refresh(db_endereco)
    return db_endereco


@router.delete("/{endereco_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_endereco(endereco_id: int, db: Session = Depends(get_db)):
    """Deletar endereço"""
    endereco = db.query(Endereco).filter(Endereco.id == endereco_id).first()
    if not endereco:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Endereço não encontrado"
        )
    
    db.delete(endereco)
    db.commit()
    return None
