import os
from dotenv import load_dotenv #carrega variáveis de ambiente
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv() # vai procurar um arquivo .env na raiz do projeto e carregar as variáveis de ambiente

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    host="localhost",
    database=os.getenv("DB_NAME"),
    username="postgres",
    password=os.getenv("DB_PASSWORD"),
    port=5432
)

engine = create_engine(
    DATABASE_URL,
    echo=True
)
Base = declarative_base()
SessionLocal = sessionmaker(engine)