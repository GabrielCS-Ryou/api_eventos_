from sqlmodel import Session, select
from domain.modelos_eventos import Evento

class EventoRepository:
    def __init__(self, session: Session):
        self.session = session

    def adicionar(self, evento: Evento):
        self.session.add(evento)
        self.session.commit()
        self.session.refresh(evento)
        return evento

    def listar(self, dono_id: int):
        return self.session.exec(select(Evento).where(Evento.dono_id == dono_id)).all()

    def editar(self, evento: Evento):
        self.session.add(evento)
        self.session.commit()
        self.session.refresh(evento)
        return evento

    def remover(self, evento_id: int, dono_id: int):
        evento = self.session.get(Evento, evento_id)
        if evento and evento.dono_id == dono_id:
            self.session.delete(evento)
            self.session.commit()
            return True
        return False
