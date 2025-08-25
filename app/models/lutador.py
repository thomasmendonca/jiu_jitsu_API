from sqlalchemy import Column, Integer, String
from app.database import Base

class Lutador(Base):
    __tablename__ = "lutadores"  # nome da tabela no Postgres

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    graduacao = Column(String(50), nullable=False)   # ex: faixa azul, roxa
    idade = Column(Integer, nullable=False)
    peso = Column(Integer, nullable=False)           # peso em kg
