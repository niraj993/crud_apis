from sqlalchemy.orm import Session
from models.user import User
from schemas.user_register_schema import UserCreateSchema



class UserValidator:

    @staticmethod
    def check_email_already_registered(user_payload: UserCreateSchema, db: Session) -> bool:
        return db.query(User).filter(User.email == user_payload.email).first()
    
    @staticmethod
    def check_phone_already_registered(user_payload:UserCreateSchema,db:Session)-> bool:
        return db.query(User).filter(User.phone_number == user_payload.phone_number).first()

    

    
