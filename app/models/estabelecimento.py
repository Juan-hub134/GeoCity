from app.core.conexao import Base
from sqlalchemy import Column, ForeignKey, BigInteger, String,Boolean, DateTime
from geoAlchemy2 import Geometry

class Estabelecimento(Base):
    __tablename__ = "estabelecimento"
    id = Column(BigInteger, primary_key=True)
    nome = Column(String(255))
    descricao = Column(String(255))
    endereco  = Column(String(255))
    categoria_id = Column(BigInteger, ForeignKey("categoria.id"))
    ativo = Column(Boolean, default=True)
    data_cadastro = Column(DateTime, default=datetime.utcnow)
    localizacao = Column(Geography(geometry_type='POINT', srid=4326))