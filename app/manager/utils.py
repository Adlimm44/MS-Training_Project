from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from app.auth.utils import decode_access_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_manager(token: str = Depends(oauth2_scheme)):
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    if payload.get("role") != "manager":
        raise HTTPException(status_code=403, detail="Access denied, managers only")
    return payload
