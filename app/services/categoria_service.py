from app.core.conexao import SessionLocal
from app.models.categoria import Categoria
from app.schemas.categoria_schemas import CategoriaSchema

def cadastrar_categoria(dados: CategoriaSchema):
    sessao = SessionLocal()

    try:
        categoria = Categoria(
            nome=dados.nome,
            descricao=dados.descricao
        )

        sessao.add(categoria)
        sessao.commit()
        sessao.refresh(categoria)

        return categoria

    finally:
        sessao.close()
