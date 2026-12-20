from app.core.conexao import Base
from sqlalchemy import Column, BigInteger, String
class Categoria(Base):
    __tablename__ = "categoria"
    id = Column(BigInteger, primary_key=True)
    nome = Column(String(50))
    descricao = Column(String(255))
