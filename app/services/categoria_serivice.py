from app.core.conexao import SessionLocal
from app.models.categoria import Categoria
from app.schemas.categoria_schemas import CategoriaSchema

sessao = SessionLocal()

def cadastrar_categoria(dados: CategoriaSchema):
    categoria = Categoria(
        nome=dados.nome,
        descricao=dados.descricao
    )
    sessao.add(categoria)
    sessao.commit()
    sessao.close()
