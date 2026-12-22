from sqlalchemy.orm import DeclarativeBase # traz a "ficha mae" pronta do SQLalchemy


class Base(DeclarativeBase): #cria a nossa Base, herdando tudo da ficha mae
    pass #não precisa de nada dentro, só precisa existir 