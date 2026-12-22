from sqlalchemy import String # tipo texto do banco
from sqlalchemy.orm import Mapped, mapped_column # ferramentas para descrever as colunas do banco
from app.database.base import Base # nosso caderno do base.py


class Cliente(Base): #Uma classe cliente, que herda base, então vai virar tabela
    __tablename__ = "clientes" #nome da tabela no banco

    #Mapped = o que guarda. Ex: int, float. 
    ##mapped_column = as regras da columa. Ex: Se é uma chave primária, pk
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(nullable=False)
    cnpj: Mapped[str | None] = mapped_column(String(14))
    cpf: Mapped[str | None] = mapped_column(String(11))
    email: Mapped[str | None] = mapped_column(String(100))
    telefone: Mapped[str] = mapped_column(String(15))