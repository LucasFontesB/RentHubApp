import uuid
from sqlalchemy import Column, String, TIMESTAMP, ForeignKey, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database.base import Base


class TenantPerson(Base):

    __tablename__ = "tenants_people"

    __table_args__ = (
        Index("idx_tenants_people_tenant", "tenant_id"),
        Index("idx_tenants_people_cpf_tenant", "tenant_id", "cpf", unique=True),
    )

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"))

    nome = Column(String)
    cpf = Column(String)

    email = Column(String)
    telefone = Column(String)

    criado_por = Column(UUID(as_uuid=True))

    criado_em = Column(TIMESTAMP, server_default=func.now())