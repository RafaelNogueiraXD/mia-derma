from pydantic import BaseModel, EmailStr, Field, ConfigDict
from datetime import datetime
from typing import Optional


# ========== Usuario Schemas ==========
class UsuarioBase(BaseModel):
    nome: str = Field(..., min_length=3, max_length=100)
    email: EmailStr


class UsuarioCreate(UsuarioBase):
    senha: str = Field(..., min_length=6)


class UsuarioUpdate(BaseModel):
    nome: Optional[str] = Field(None, min_length=3, max_length=100)
    email: Optional[EmailStr] = None
    senha: Optional[str] = Field(None, min_length=6)


class UsuarioResponse(UsuarioBase):
    id: int
    data_criacao: datetime

    model_config = ConfigDict(from_attributes=True)


# ========== Medico Schemas ==========
class MedicoBase(UsuarioBase):
    especialidade: str = Field(..., min_length=3)
    CRM: str = Field(..., min_length=5)


class MedicoCreate(MedicoBase):
    senha: str = Field(..., min_length=6)


class MedicoUpdate(BaseModel):
    nome: Optional[str] = Field(None, min_length=3, max_length=100)
    email: Optional[EmailStr] = None
    senha: Optional[str] = Field(None, min_length=6)
    especialidade: Optional[str] = None
    CRM: Optional[str] = None


class MedicoResponse(MedicoBase):
    id: int
    data_criacao: datetime

    model_config = ConfigDict(from_attributes=True)


# ========== Endereco Schemas ==========
class EnderecoBase(BaseModel):
    cep: str = Field(..., pattern=r'^\d{5}-?\d{3}$')
    logradouro: str
    numero: str
    complemento: Optional[str] = None
    bairro: str
    cidade: str
    estado: str = Field(..., min_length=2, max_length=2)
    pais: str = "Brasil"
    tipo: str = "residencial"
    is_principal: bool = False


class EnderecoCreate(EnderecoBase):
    usuario_id: int


class EnderecoUpdate(BaseModel):
    cep: Optional[str] = Field(None, pattern=r'^\d{5}-?\d{3}$')
    logradouro: Optional[str] = None
    numero: Optional[str] = None
    complemento: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = Field(None, min_length=2, max_length=2)
    pais: Optional[str] = None
    tipo: Optional[str] = None
    is_principal: Optional[bool] = None


class EnderecoResponse(EnderecoBase):
    id: int
    usuario_id: int

    model_config = ConfigDict(from_attributes=True)


# ========== Convenio Schemas ==========
class ConvenioBase(BaseModel):
    nome: str
    codigo_ans: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[EmailStr] = None
    site: Optional[str] = None
    ativo: bool = True


class ConvenioCreate(ConvenioBase):
    pass


class ConvenioUpdate(BaseModel):
    nome: Optional[str] = None
    codigo_ans: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[EmailStr] = None
    site: Optional[str] = None
    ativo: Optional[bool] = None


class ConvenioResponse(ConvenioBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# ========== Analise Schemas ==========
class AnaliseBase(BaseModel):
    imagem: str
    resultadoIA: Optional[str] = None


class AnaliseCreate(AnaliseBase):
    usuario_id: int


class AnaliseUpdate(BaseModel):
    imagem: Optional[str] = None
    resultadoIA: Optional[str] = None


class AnaliseResponse(AnaliseBase):
    id: int
    usuario_id: int
    data_analise: datetime

    model_config = ConfigDict(from_attributes=True)


# ========== Historico Schemas ==========
class HistoricoBase(BaseModel):
    resultado: Optional[str] = None


class HistoricoCreate(HistoricoBase):
    usuario_id: int
    analise_id: int


class HistoricoResponse(HistoricoBase):
    id: int
    usuario_id: int
    analise_id: int
    data: datetime

    model_config = ConfigDict(from_attributes=True)


# ========== Relatorio Schemas ==========
class RelatorioBase(BaseModel):
    conteudo: Optional[str] = None


class RelatorioCreate(RelatorioBase):
    usuario_id: int
    analise_id: int


class RelatorioResponse(RelatorioBase):
    id: int
    usuario_id: int
    analise_id: int
    data: datetime

    model_config = ConfigDict(from_attributes=True)


# ========== Agendamento Schemas ==========
class AgendamentoBase(BaseModel):
    data_consulta: datetime
    tipo_consulta: str
    status: str = "agendado"


class AgendamentoCreate(AgendamentoBase):
    usuario_id: int
    medico_id: int


class AgendamentoUpdate(BaseModel):
    data_consulta: Optional[datetime] = None
    tipo_consulta: Optional[str] = None
    status: Optional[str] = None


class AgendamentoResponse(AgendamentoBase):
    id: int
    usuario_id: int
    medico_id: int

    model_config = ConfigDict(from_attributes=True)


# ========== Notificacao Schemas ==========
class NotificacaoBase(BaseModel):
    mensagem: str
    lida: bool = False


class NotificacaoCreate(NotificacaoBase):
    usuario_id: int


class NotificacaoUpdate(BaseModel):
    mensagem: Optional[str] = None
    lida: Optional[bool] = None


class NotificacaoResponse(NotificacaoBase):
    id: int
    usuario_id: int
    data_envio: datetime

    model_config = ConfigDict(from_attributes=True)
