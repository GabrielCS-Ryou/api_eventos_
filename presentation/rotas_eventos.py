from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from persistence.eventos_repository import EventoRepository
from domain.modelos_eventos import Evento
from infrastructure.jwt_provider import get_current_user  # supondo que já exista
from infrastructure.utils_db import get_session          # função para abrir sessão

router = APIRouter()

@router.post("/eventos")
def criar_evento(evento: Evento, session: Session = Depends(get_session), usuario=Depends(get_current_user)):
    repo = EventoRepository(session)
    evento.dono_id = usuario.id
    return repo.adicionar(evento)

@router.get("/eventos")
def listar_eventos(session: Session = Depends(get_session), usuario=Depends(get_current_user)):
    repo = EventoRepository(session)
    return repo.listar(usuario.id)

@router.put("/eventos/{evento_id}")
def editar_evento(evento_id: int, evento: Evento, session: Session = Depends(get_session), usuario=Depends(get_current_user)):
    repo = EventoRepository(session)
    existente = session.get(Evento, evento_id)
    if not existente or existente.dono_id != usuario.id:
        raise HTTPException(status_code=403, detail="Não autorizado")
    existente.titulo = evento.titulo
    existente.descricao = evento.descricao
    existente.data = evento.data
    return repo.editar(existente)

@router.delete("/eventos/{evento_id}")
def remover_evento(evento_id: int, session: Session = Depends(get_session), usuario=Depends(get_current_user)):
    repo = EventoRepository(session)
    sucesso = repo.remover(evento_id, usuario.id)
    if not sucesso:
        raise HTTPException(status_code=403, detail="Não autorizado")
    return {"msg": "Evento removido com sucesso"}
