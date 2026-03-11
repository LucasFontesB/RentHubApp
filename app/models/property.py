import uuid
from sqlalchemy import Column, String, TIMESTAMP, ForeignKey, Numeric, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database.base import Base


class Property(Base):

    __tablename__ = "properties"

    __table_args__ = (
        Index("idx_properties_tenant", "tenant_id"),
        Index("idx_properties_status", "status"),
        Index("idx_properties_tenant_status", "tenant_id", "status"),
    )

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"))

    nome = Column(String)
    endereco = Column(String)

    cidade = Column(String)
    estado = Column(String)

    tipo = Column(String)

    valor_aluguel = Column(Numeric(10,2))

    status = Column(String)

    criado_por = Column(UUID(as_uuid=True))

    criado_em = Column(TIMESTAMP, server_default=func.now())