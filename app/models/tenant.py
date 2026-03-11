import uuid
from sqlalchemy import Column, String, Boolean, TIMESTAMP, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database.base import Base


class Tenant(Base):

    __tablename__ = "tenants"

    __table_args__ = (
        Index("idx_tenants_email", "email"),
    )

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    nome = Column(String, nullable=False)
    responsavel = Column(String)

    email = Column(String)
    telefone = Column(String)

    cpf = Column(String)
    cnpj = Column(String)

    plano = Column(String)

    ativo = Column(Boolean, default=True)

    criado_por = Column(UUID(as_uuid=True))

    criado_em = Column(TIMESTAMP, server_default=func.now())