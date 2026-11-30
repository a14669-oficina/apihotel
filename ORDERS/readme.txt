#configurar o env.py da pasta alembic
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

Linha 26, alterar para
from models import Base
target_metadata = Base.metadata

#criar o ficheiro de migracao
alembic revision --autogenerate -m "Criacao das tabelas base"
#executar o ficheiro da migracao
alembic upgrade head

# O que é uma dependencia no SQL Alchemy?
# É uma funcao que devolve um valor que vai ser utilizado como parametro de outras funcoes
#parametro em outras funcoes