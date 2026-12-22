from sqlalchemy import create_engine #cria a conexão com o banco 
from sqlalchemy.orm import sessionmaker #cria sessões para operações no banco


import os #permite acessar variáveis de ambiente 
from dotenv import load_dotenv #permite carregar informações do arquivo .env

load_dotenv() #carrega as variáveis do arquivo .env

DATABASE_URL = os.getenv("DATABASE_URL") #busca a URL de conexão no .env

engine = create_engine(DATABASE_URL) #cria o mecanismo de conexão com o postgre

SessionLocal = sessionmaker(
    autocommit=False, # não confirma transações automaticamente 
    autoflush=False, #não envia alterações automaticamente ao banco
    bind=engine #vincula as sessões ao nosso banco
)