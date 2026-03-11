import uuid
from sqlalchemy import Column, String, TIMESTAMP, ForeignKey, Numeric, Integer, Date, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database.base import Base


class Contract(Base):

    __tablename__ = "contracts"

    __table_args__ = (
        Index("idx_contracts_tenant", "tenant_id"),
        Index("idx_contracts_property", "property_id"),
        Index("idx_contracts_tenant_person", "tenant_person_id"),
        Index("idx_contracts_status", "status"),
        Index("idx_contracts_tenant_status", "tenant_id", "status"),
    )

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"))

    property_id = Column(UUID(as_uuid=True), ForeignKey("properties.id"))
    tenant_person_id = Column(UUID(as_uuid=True), ForeignKey("tenants_people.id"))

    valor_aluguel = Column(Numeric(10,2))

    dia_vencimento = Column(Integer)

    data_inicio = Column(Date)
    data_fim = Column(Date)

    indice_reajuste = Column(String)

    contrato_path = Column(String)

    status = Column(String)

    criado_por = Column(UUID(as_uuid=True))

    criado_em = Column(TIMESTAMP, server_default=func.now())