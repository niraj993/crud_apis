from fastapi import HTTPException
from models.user import User
from sqlalchemy.orm import Session
from configs.constants import STATUS_CODE,MESSAGE,DATA,USER_ID
from configs.response_messages import USER_FETCHED_SUCCESS,USER_DELETED_SUCCESS,USER_UPDATED_SUCCESS,USER_NOT_FOUND
from fastapi.responses import JSONResponse
from schemas.user_response_schema import UserResponseSchema
from fastapi.encoders import jsonable_encoder
from fastapi import Query,Depends
from sqlalchemy.orm import Session
from configs.database import get_db



class UserController:
    

    def get_users(self,
        skip: int = Query(0, ge=0, description="Number of records to skip"),
        limit: int = Query(10, ge=1, le=100, description="Number of records to return"),
        db: Session = Depends(get_db)):
        users = db.query(User).offset(skip).limit(limit).all()
        total = db.query(User).count()
        return JSONResponse(status_code=200,content=jsonable_encoder({STATUS_CODE:200,MESSAGE:USER_FETCHED_SUCCESS,DATA:[UserResponseSchema.model_validate(user).model_dump() for user in users]}))
    


    def get_user_or_404(self,user_id:int,db:Session)->User:
        user:User | None = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=404,detail={STATUS_CODE:404,MESSAGE:USER_NOT_FOUND})
        return user
    
    

    def get_user_by_id(self,user_id:int,db:Session)->JSONResponse:
        user = self.get_user_or_404(user_id=user_id,db=db)
        return JSONResponse(status_code=200,content=jsonable_encoder({STATUS_CODE:200,MESSAGE:USER_FETCHED_SUCCESS,DATA:[UserResponseSchema.model_validate(user).model_dump()]}))
    


    def update_user_by_id(self,user_id:int,db:Session)->JSONResponse:
        user = self.get_user_or_404(user_id=user_id,db=db)



    def delete_user_by_id(self,user_id:int,db:Session)->JSONResponse:
        user = self.get_user_or_404(user_id=user_id,db=db)
        db.delete(user)
        db.commit()
        return JSONResponse(status_code=200,content={STATUS_CODE:200,MESSAGE:USER_DELETED_SUCCESS})


