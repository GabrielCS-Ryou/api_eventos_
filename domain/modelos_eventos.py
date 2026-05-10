from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Evento(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    titulo: str
    descricao: str
    data: datetime
    dono_id: int  # usuário dono do evento
