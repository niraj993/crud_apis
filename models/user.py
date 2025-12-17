from sqlalchemy import Column,BigInteger,String,Boolean,DateTime,Index
from configs.database import Base
from configs.constants import USERS_TABLE
from sqlalchemy import func
import uuid
from sqlalchemy.dialects.mysql import CHAR



class User(Base):
    __tablename__ = USERS_TABLE

    id = Column(BigInteger,primary_key=True,index=True)
    uuid = Column(CHAR(36), unique=True, default=lambda: str(uuid.uuid4()), nullable=False, index=True)
    full_name = Column(String(100),nullable=False)
    email = Column(String(320),unique=True,nullable=False)
    phone_number = Column(String(15),unique=True,nullable=False)
    hashed_password = Column(String(255),nullable=False)
    is_active = Column(Boolean,default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True),server_default=func.now())
    updated_at = Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())


    __table_args__ = (
        Index("idx_user_email", "email"),
        Index("idx_user_phone", "phone_number"),
        Index("idx_user_verified", "is_verified"),
        Index("idx_user_created", "created_at"),
    )

