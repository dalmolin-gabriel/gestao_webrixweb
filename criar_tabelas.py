from app.database.base import Base # o caderno, com a lista de tabelas
from app.database.connection import engine # a conexão com o banco
from app.models.cliente import Cliente # importa o model, para ele ser anotado no caderno 

print(Base.metadata.tables.keys()) #mostra as tabelas criadas
Base.metadata.create_all(bind=engine) # constroi no banco todas as tabelas do caderno 
print("Deu certo") # avisa que deu certo 