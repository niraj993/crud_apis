from fastapi import APIRouter,Depends,Query
from configs.constants import USER
from controllers.user_controller import UserController
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from configs.endpoints import USERS_ENDPOINT
from configs.constants import HTTP_METHODS,GET,PUT,DELETE,MESSAGE,STATUS_CODE
from configs.database import get_db
from sqlalchemy.orm import Session
from typing import Optional
from configs.response_messages import USER_ID_REQUIRED_FOR_DELETE,METHOD_NOT_ALLOWED


router:APIRouter = APIRouter(tags=[USER])
user_controller_obj:UserController = UserController()


@router.api_route(path=USERS_ENDPOINT,response_class=JSONResponse,methods=HTTP_METHODS)
async def user(request: Request,user_id:Optional[int] = None,skip:int = Query(0,ge=0),limit:int =Query(10, ge=1, le=100), db: Session = Depends(get_db)):
    if request.method == GET:
        if user_id:
            return user_controller_obj.get_user_by_id(user_id=user_id,db=db)
        return user_controller_obj.get_users(skip=skip,limit=limit,db=db)
    
    elif request.method == DELETE:
        if not user_id:
            return JSONResponse(status_code=400,content={STATUS_CODE:400,MESSAGE:USER_ID_REQUIRED_FOR_DELETE})
        return user_controller_obj.delete_user_by_id(user_id=user_id,db=db)
    
    elif request.method == PUT:
        pass
    

    

    
    

