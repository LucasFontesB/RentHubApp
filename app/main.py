from fastapi import FastAPI

from app.routers import auth_router
from app.routers import property_router
#from app.routers import tenant_router
#from app.routers import contract_router
#from app.routers import payment_router

app = FastAPI(
    title="RentHub API",
    version="1.0"
)

app.include_router(auth_router.router, prefix="/auth", tags=["Auth"])
app.include_router(property_router.router, prefix="/properties", tags=["Properties"])
#app.include_router(tenant_router.router, prefix="/tenants", tags=["Tenants"])
#app.include_router(contract_router.router, prefix="/contracts", tags=["Contracts"])
#app.include_router(payment_router.router, prefix="/payments", tags=["Payments"])


@app.get("/")
def home():
    return {"message": "RentHub API funcionando"}