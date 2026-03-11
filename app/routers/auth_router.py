from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.deps import get_db
from app.models.user import User
from app.core.security import hash_password, verify_password
from app.core.jwt import create_access_token

from app.schemas.auth_schema import RegisterSchema, LoginSchema
router = APIRouter()

@router.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Usuário não encontrado"
        )

    if not verify_password(data.password, user.senha_hash):
        raise HTTPException(
            status_code=401,
            detail="Senha inválida"
        )

    token = create_access_token(
        {
            "user_id": str(user.id),
            "tenant_id": str(user.tenant_id)
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@router.post("/register")
def register(data: RegisterSchema, db: Session = Depends(get_db)):

    # verificar email
    existing_user = db.query(User).filter(
        User.email == data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email já cadastrado"
        )

    # criar tenant
    tenant = Tenant(
        nome=data.empresa
    )

    db.add(tenant)
    db.commit()
    db.refresh(tenant)

    # criar usuário admin
    user = User(
        nome=data.nome,
        email=data.email,
        tenant_id=tenant.id,
        senha_hash=hash_password(data.password),
        role="admin"
    )

    db.add(user)
    db.commit()

    token = create_access_token(
        {
            "user_id": str(user.id),
            "tenant_id": str(tenant.id)
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }