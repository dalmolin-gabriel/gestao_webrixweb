from sqlalchemy import text #permite executar comandos SQL
from app.database.connection import engine #importa o engine do nosso projeto

try:
    with engine.connect() as connection: #tenta estabelecer conexão com o postgre
        resultado = connection.execute(
            text("SELECT 1") #executa uma comnsulta simples para testar o banco
        )
        print("Resultado:", resultado.scalar())#exibe o resutado da consulta
    print("Conexão com PostgreSQL realizada com sucesso")

except Exception as erro: #captura possíveis erros durante o teste
    print("Erro ao conectar com o banco:")
    print(erro)