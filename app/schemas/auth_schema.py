from pydantic import BaseModel, EmailStr

class RegisterSchema(BaseModel):

    nome: str
    email: EmailStr
    password: str
    tenant_id: str
    telefone: str | None = None


class LoginSchema(BaseModel):

    email: EmailStr
    password: str