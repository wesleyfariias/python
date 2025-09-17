from sqlalchemy import \
    Column, Integer, String, ForeignKey
from database import Base


class Estudante(Base):
    _tablename_ = 'estudantes'
    id = Column(
                Integer, 
                primary_key=True, 
                index=True
        )

    nome = Column(
        String,(100),
        nullable=False
    )

    idade = Column(
        Integer,
        nullable=False
    )


class Matricula(Base):
    _tablename_ = 'matriculas'
    id = Column(
        Integer,
        primary_key=True,
        index=True
    )
    estudante_id = Column(
        Integer,
        ForeignKey('estudantes.id'),
        nullable=False
    )
    nome_disciplina = Column(
        String(100),
        nullable=False
    )