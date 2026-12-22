from pydantic import BaseModel, ConfigDict # ferramenta que confere os dados que na API


class ClienteBase(BaseModel): # PAI: os campos que todo formulário de cliente tem
    nome: str
    telefone: str
    cnpj: str | None = None
    cpf: str | None = None
    email: str | None = None

class ClienteCreate(ClienteBase): # cadastro: é igual ao pai, não precisa de mais nada
    pass



class ClienteResponse(ClienteBase): # resposta: tudo do pai + o id
    id: int

    model_config = ConfigDict(from_attributes=True) # deixa ler direto do model do banco 