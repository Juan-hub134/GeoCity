from fastapi import APIRouter
from app.schemas.categoria_schemas import CategoriaSchema
from app.services.categoria_service import cadastrar_categoria

router = APIRouter()

@router.post("/categorias", status_code=201)
def cadastrar_categoria(categoria: CategoriaSchema):
    return cadastrar_categoria(categoria)