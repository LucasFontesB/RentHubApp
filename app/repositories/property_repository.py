from app.repositories.tenant_repository import TenantRepository
from app.models.property import Property


class PropertyRepository(TenantRepository[Property]):

    def __init__(self):
        super().__init__(Property)