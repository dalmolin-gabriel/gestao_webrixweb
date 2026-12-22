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


