from app.database.conexao import Base

class Categoria(Base):
    __tablename__ = "categoria"
    id = Column(Integer, primary_key=True)
    nome = Column(String(50))
