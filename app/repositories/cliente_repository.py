from sqlalchemy.orm import Session #o tipo sessão (a conversa com o banco)
from app.models.cliente import Cliente
from app.schemas.cliente import ClienteCreate
from sqlalchemy import select


def criar(db: Session, dados: ClienteCreate) -> Cliente:
    cliente = Cliente(** dados.model_dump())
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente


def listar(db: Session) -> list[Cliente]:
    consulta = select(Cliente)
    resultado = db.scalars(consulta)
    return list(resultado.all())


def buscar_por_id(db: Session, cliente_id: int) -> Cliente | None:
    return db.get(Cliente, cliente_id)


def buscar_por_telefone(db: Session, cliente_telefone: str) -> Cliente | None:
    consulta = select(Cliente).where(Cliente.telefone == cliente_telefone)
    resultado = db.scalar(consulta)
    return resultado


def buscar_por_cpf(db: Session, cliente_cpf: str) -> Cliente | None:
    consulta = select(Cliente).where(Cliente.cpf == cliente_cpf)
    resultado = db.scalar(consulta)
    return resultado


def buscar_por_cnpj(db: Session, cliente_cnpj: str) -> Cliente | None:
    consulta = select(Cliente).where(Cliente.cnpj == cliente_cnpj)
    resultado = db.scalar(consulta)
    return resultado


def buscar_por_email(db: Session, cliente_email: str) -> Cliente | None:
    consulta = select(Cliente).where(Cliente.email == cliente_email)
    resultado = db.scalar(consulta)
    return resultado