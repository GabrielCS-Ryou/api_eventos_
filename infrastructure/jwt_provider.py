from datetime import datetime, timedelta, timezone
from typing import Literal
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt
from jwt import ExpiredSignatureError, InvalidTokenError

SECRET_KEY = "SEGREDO"
ALGORITHM = "HS256"

# Dependência para extrair o token do header Authorization
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def generate(payload: dict, tipo: Literal['access', 'refresh']):
    expiracao = datetime.now(timezone.utc) + timedelta(seconds=60)
    if tipo == 'refresh':
        expiracao = datetime.now(timezone.utc) + timedelta(minutes=10)

    payload['exp'] = int(expiracao.timestamp())
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

def decode(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except ExpiredSignatureError:
        raise Exception("Token expirado")
    except InvalidTokenError:
        raise Exception("Token inválido")

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = decode(token)
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Token inválido")
        # retorna um objeto simples com o id do usuário
        return {"id": user_id}
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))
