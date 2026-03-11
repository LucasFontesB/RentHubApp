import uuid
from sqlalchemy import Column, String, Boolean, TIMESTAMP, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database.base import Base


class User(Base):

    __tablename__ = "users"

    __table_args__ = (
        Index("idx_users_email", "email", unique=True),
        Index("idx_users_tenant", "tenant_id"),
        Index("idx_users_tenant_role", "tenant_id", "role"),
    )

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"))

    nome = Column(String, nullable=False)

    email = Column(String, nullable=False)
    telefone = Column(String)

    senha_hash = Column(String, nullable=False)

    role = Column(String)

    ativo = Column(Boolean, default=True)

    criado_por = Column(UUID(as_uuid=True))

    criado_em = Column(TIMESTAMP, server_default=func.now())