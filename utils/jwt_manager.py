from datetime import datetime, timedelta,timezone
from jose import jwt
from typing import Dict, Any
from fastapi import HTTPException
from fastapi.responses import JSONResponse
from configs.constants import SECRET_KEY,ACCESS_TOKEN_EXPIRE_MINUTES,ALGORITHM,REFRESH_TOKEN_EXPIRE_DAYS,EXP,STATUS_CODE,MESSAGE
from configs.response_messages import TOKEN_DOES_NOT_CONTAIN_MESSAGE,TOKEN_HAS_EXPIRED_MESSAGE,INVALID_TOKEN_MESSAGE
from jose.exceptions import JWTError, ExpiredSignatureError

class JWTManager:
    """Handles creation of access and refresh tokens."""

    def __init__(
        self,
        secret_key: str=SECRET_KEY,
        algorithm: str = ALGORITHM,
        access_token_expire_minutes: int = ACCESS_TOKEN_EXPIRE_MINUTES,
        refresh_token_expire_days: int = REFRESH_TOKEN_EXPIRE_DAYS,
    ):
        self.secret_key = secret_key
        self.algorithm = algorithm
        self.access_token_expire_minutes = access_token_expire_minutes
        self.refresh_token_expire_days = refresh_token_expire_days



    def generate_token(self, data: Dict[str, Any], expires_delta: timedelta) -> str:
        """Internal method to create JWT token with expiration."""
        to_encode = data.copy()
        expire = datetime.utcnow() + expires_delta
        to_encode.update({EXP: expire})
        return jwt.encode(to_encode, self.secret_key, algorithm=self.algorithm)


    def create_access_token(self, data: Dict[str, Any]) -> str:
        """Generate access token with short expiry."""
        return self.generate_token(data=data,expires_delta=timedelta(days=self.refresh_token_expire_days))


    def create_refresh_token(self, data: Dict[str, Any]) -> str:
        """Generate refresh token with long expiry."""
        return self.generate_token(data=data,expires_delta=timedelta(days=self.refresh_token_expire_days))


    def verify_token(self,token:str)->dict | JSONResponse:
        try:
            decoded_payload:dict = jwt.decode(token=token,key=self.secret_key,algorithms=[self.algorithm])
            print("===================>decoded",decoded_payload)
        except ExpiredSignatureError:
            return JSONResponse(status_code=401,content={STATUS_CODE: 401,MESSAGE: TOKEN_HAS_EXPIRED_MESSAGE})
        except JWTError:
            return JSONResponse(status_code=401,content={STATUS_CODE: 401,MESSAGE: INVALID_TOKEN_MESSAGE})
        expiration_timestamp: int = decoded_payload.get(EXP)
        if not expiration_timestamp:
            raise HTTPException(status_code=401,detail={STATUS_CODE:401,MESSAGE:TOKEN_DOES_NOT_CONTAIN_MESSAGE})
        expiration_time = datetime.fromtimestamp(
                expiration_timestamp,
                tz=timezone.utc
            )
        if expiration_time < datetime.now(timezone.utc):
            raise HTTPException(status_code=401,detail={STATUS_CODE:401,MESSAGE:TOKEN_HAS_EXPIRED_MESSAGE})
        return decoded_payload
    
