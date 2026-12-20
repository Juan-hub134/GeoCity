from pydantic import BaseModel

class CategoriaSchema(BaseModel):
    nome: str
    descricao: str