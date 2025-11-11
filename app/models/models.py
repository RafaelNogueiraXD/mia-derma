from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey, Table
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database.database import Base

# Tabela de associação para relacionamento muitos-para-muitos entre Medico e Convenio
medico_convenio = Table(
    'medico_convenio',
    Base.metadata,
    Column('medico_id', Integer, ForeignKey('medicos.id'), primary_key=True),
    Column('convenio_id', Integer, ForeignKey('convenios.id'), primary_key=True)
)


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    senha = Column(String, nullable=False)
    data_criacao = Column(DateTime, default=datetime.utcnow)
    
    # Relacionamentos
    analises = relationship("Analise", back_populates="usuario", cascade="all, delete-orphan")
    historicos = relationship("Historico", back_populates="usuario", cascade="all, delete-orphan")
    relatorios = relationship("Relatorio", back_populates="usuario", cascade="all, delete-orphan")
    agendamentos = relationship("Agendamento", back_populates="usuario", cascade="all, delete-orphan")
    notificacoes = relationship("Notificacao", back_populates="usuario", cascade="all, delete-orphan")
    enderecos = relationship("Endereco", back_populates="usuario", cascade="all, delete-orphan")


class Medico(Usuario):
    __tablename__ = "medicos"

    id = Column(Integer, ForeignKey("usuarios.id"), primary_key=True)
    especialidade = Column(String, nullable=False)
    CRM = Column(String, unique=True, nullable=False)
    
    # Relacionamentos
    agendamentos_medico = relationship("Agendamento", back_populates="medico", foreign_keys="Agendamento.medico_id")
    convenios = relationship("Convenio", secondary=medico_convenio, back_populates="medicos")


class Endereco(Base):
    __tablename__ = "enderecos"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    cep = Column(String, nullable=False)
    logradouro = Column(String, nullable=False)
    numero = Column(String, nullable=False)
    complemento = Column(String)
    bairro = Column(String, nullable=False)
    cidade = Column(String, nullable=False)
    estado = Column(String, nullable=False)
    pais = Column(String, default="Brasil")
    tipo = Column(String, default="residencial")
    is_principal = Column(Boolean, default=False)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="enderecos")


class Convenio(Base):
    __tablename__ = "convenios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    codigo_ans = Column(String, unique=True)
    telefone = Column(String)
    email = Column(String)
    site = Column(String)
    ativo = Column(Boolean, default=True)
    
    # Relacionamentos
    medicos = relationship("Medico", secondary=medico_convenio, back_populates="convenios")


class Analise(Base):
    __tablename__ = "analises"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    imagem = Column(String, nullable=False)  # caminho da imagem
    resultadoIA = Column(String)
    data_analise = Column(DateTime, default=datetime.utcnow)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="analises")
    historicos = relationship("Historico", back_populates="analise", cascade="all, delete-orphan")
    relatorios = relationship("Relatorio", back_populates="analise", cascade="all, delete-orphan")


class Historico(Base):
    __tablename__ = "historicos"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    analise_id = Column(Integer, ForeignKey("analises.id"), nullable=False)
    data = Column(DateTime, default=datetime.utcnow)
    resultado = Column(String)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="historicos")
    analise = relationship("Analise", back_populates="historicos")


class Relatorio(Base):
    __tablename__ = "relatorios"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    analise_id = Column(Integer, ForeignKey("analises.id"), nullable=False)
    data = Column(DateTime, default=datetime.utcnow)
    conteudo = Column(String)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="relatorios")
    analise = relationship("Analise", back_populates="relatorios")


class Agendamento(Base):
    __tablename__ = "agendamentos"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    medico_id = Column(Integer, ForeignKey("medicos.id"), nullable=False)
    data_consulta = Column(DateTime, nullable=False)
    tipo_consulta = Column(String, nullable=False)
    status = Column(String, default="agendado")  # agendado, cancelado, concluído
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="agendamentos")
    medico = relationship("Medico", back_populates="agendamentos_medico", foreign_keys=[medico_id])


class Notificacao(Base):
    __tablename__ = "notificacoes"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    mensagem = Column(String, nullable=False)
    data_envio = Column(DateTime, default=datetime.utcnow)
    lida = Column(Boolean, default=False)
    
    # Relacionamentos
    usuario = relationship("Usuario", back_populates="notificacoes")
