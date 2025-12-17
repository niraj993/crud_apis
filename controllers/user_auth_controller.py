from sqlalchemy.orm import Session
from schemas.user_register_schema import UserCreateSchema
from models.user import User
from fastapi.responses import JSONResponse
from utils.user_validator import UserValidator
from fastapi import HTTPException
from configs.constants import MESSAGE,USER_ID,EMAIL_ID,ACCESS_TOKEN,REFRESH_TOKEN,STATUS_CODE,ERROR
from configs.response_messages import EMAIL_ALREADY_EXISTS,REGISTER_SUCC_MESSAGE,PHONE_NUMBER_ALREADY_REGISTERED,EMAIL_DOES_NOT_EXIST,INVALID_PASSWORD,LOGIN_SUCCESS_MESSAGE
from utils.password_utils import hash_password,verify_password
from utils.jwt_manager import JWTManager
from typing import Dict



jwt_manager_obj:JWTManager= JWTManager()



class UserAuthController:


    @staticmethod
    def user_regiser(user_request_payload:UserCreateSchema,db:Session)->HTTPException | JSONResponse:
        if UserValidator.check_email_already_registered(user_payload=user_request_payload,db=db):
            raise HTTPException(status_code=400,detail={STATUS_CODE:400,MESSAGE:EMAIL_ALREADY_EXISTS})
        if UserValidator.check_phone_already_registered(user_payload=user_request_payload,db=db):
            raise HTTPException(status_code=400,detail={STATUS_CODE:400,MESSAGE:PHONE_NUMBER_ALREADY_REGISTERED})
        try:
            new_user = User(full_name=user_request_payload.full_name,email=user_request_payload.email,phone_number=user_request_payload.phone_number,
                hashed_password=hash_password(user_request_payload.password)
            )
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            return JSONResponse(status_code=201,content={STATUS_CODE:201,MESSAGE:REGISTER_SUCC_MESSAGE,USER_ID:new_user.id})
        except Exception as e:
            raise HTTPException(status_code=500,detail={STATUS_CODE:500,ERROR:str(e)})
        



    @staticmethod
    def user_login(user_request_payload:UserCreateSchema,db:Session)->HTTPException|JSONResponse:
        user_obj: User | None = UserValidator.check_email_already_registered(
            user_payload=user_request_payload,
            db=db
        )
        if not user_obj:
            raise HTTPException(status_code=404,detail={STATUS_CODE:404,MESSAGE:EMAIL_DOES_NOT_EXIST})
        
        if not verify_password(plain_password=user_request_payload.password,hashed_password=user_obj.hashed_password):
            raise HTTPException(status_code=401,detail={STATUS_CODE:401,MESSAGE:INVALID_PASSWORD})
        jwt_payload_data:Dict[int,str] = {USER_ID:user_obj.id,EMAIL_ID:user_obj.email}
        try:
            return JSONResponse(status_code=200,
                                content={STATUS_CODE:200,MESSAGE:LOGIN_SUCCESS_MESSAGE,ACCESS_TOKEN:jwt_manager_obj.create_access_token(data=jwt_payload_data),
                                REFRESH_TOKEN:jwt_manager_obj.create_refresh_token(data=jwt_payload_data)})
        except Exception as e:
            raise HTTPException(status_code=500,detail={STATUS_CODE:500,ERROR:str(e)})

        
        
