from fastapi import Request
from fastapi import HTTPException
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.status import HTTP_401_UNAUTHORIZED
from configs.constants import PUBLIC_PATHS,AUTHORIZATION,BEARER,MESSAGE,STATUS_CODE
from utils.jwt_manager import JWTManager
from configs.response_messages import AUTH_HEADER_MISSING_MESSAGE


jwt_manager_obj:JWTManager= JWTManager()


class AuthMiddleware(BaseHTTPMiddleware):


    async def dispatch(self, request: Request, call_next):
        if request.url.path in PUBLIC_PATHS:
            return await call_next(request)
        auth_header: str | None = request.headers.get(AUTHORIZATION)
        if not auth_header or not auth_header.startswith(BEARER):
            return JSONResponse(
                status_code=HTTP_401_UNAUTHORIZED,
                content={
                    STATUS_CODE: HTTP_401_UNAUTHORIZED,
                    MESSAGE: AUTH_HEADER_MISSING_MESSAGE
                }
            )
        token = auth_header.split(" ")[1]
        print("=================token",token)
        payload = jwt_manager_obj.verify_token(token=token)
        print("===============>payload",payload)
        request.state.user = payload 
        response = await call_next(request)
        return response

