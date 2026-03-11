import uuid
from sqlalchemy import Column, String, TIMESTAMP, ForeignKey, Numeric, Date, Index
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.database.base import Base


class Payment(Base):

    __tablename__ = "payments"

    __table_args__ = (
        Index("idx_payments_contract", "contract_id"),
        Index("idx_payments_tenant", "tenant_id"),
        Index("idx_payments_status", "status"),
        Index("idx_payments_due", "vencimento"),
        Index("idx_payments_tenant_status", "tenant_id", "status"),
        Index("idx_payments_reference", "mes_referencia"),
        Index("idx_payments_tenant_contract", "tenant_id", "contract_id"),
    )

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"))

    contract_id = Column(UUID(as_uuid=True), ForeignKey("contracts.id"))

    mes_referencia = Column(Date)

    valor = Column(Numeric(10,2))

    vencimento = Column(Date)
    data_pagamento = Column(Date)

    status = Column(String)

    criado_por = Column(UUID(as_uuid=True))

    criado_em = Column(TIMESTAMP, server_default=func.now())