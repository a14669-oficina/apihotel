from fastapi import APIRouter
from models import User, db
from sqlalchemy.orm import sessionmaker

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") #http://127.0.0.1:8000/auth/
async def index():
    return {"message": "You have acessed the auth routes"}, 200

@auth_router.post("/register")
async def register(name: str, email: str, password: str):
    #abrir uma nova sessao
    Session = sessionmaker()
    session = Session()

    #saber se o utilizador ja esta registado
    user = session.query(User).filter(User.email == email).first()
    
    if user:
        return {"message": "An user with this email already exists"}
    else:
        new_user = User(name,email,password)
        session.add(new_user)
        session.commit()
        return {"message": "User registered with success"}

#erros de seguranca no codigo
# - Parametro da funcao um User e nao "dados soltos"
# - Falta o HTTP code status
# - Password nao esta criptografada
# - Nao ha fecho da sessao
# - Nao ha garantia que o commit seja cempletamente executado