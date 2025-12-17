from fastapi import APIRouter
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from schemas.user_login_schema import UserLoginSchema
from configs.constants import AUTH
from schemas.user_register_schema import UserCreateSchema
from configs.endpoints import LOGIN_ENDPOINT,REGISTER_ENDPOINT
from configs.constants import REGISTER_DESCRIPTION,REGISTER_SUMMARY,LOGIN_DESCRIPTION,LOGIN_SUMMARY
from configs.database import get_db
from fastapi import Depends
from sqlalchemy.orm import Session
from controllers.user_auth_controller import UserAuthController



router:APIRouter = APIRouter(tags=[AUTH])



@router.post(path=REGISTER_ENDPOINT,description=REGISTER_DESCRIPTION,summary=REGISTER_SUMMARY)
async def sign_up(request:Request,user_create_payload:UserCreateSchema,db: Session = Depends(get_db))->JSONResponse:
    return UserAuthController.user_regiser(user_request_payload=user_create_payload,db=db)




@router.post(path=LOGIN_ENDPOINT,description=LOGIN_DESCRIPTION,summary=LOGIN_SUMMARY)
async def sign_in(request:Request,user_login_payload:UserLoginSchema,db: Session = Depends(get_db))->JSONResponse:
    return UserAuthController.user_login(user_request_payload=user_login_payload,db=db)



