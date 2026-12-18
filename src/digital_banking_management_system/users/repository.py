from sqlalchemy import select
from sqlalchemy.orm import Session

from digital_banking_management_system.users.models import User , Role

class UserRepository:
    
    def __init__(self,db: Session):
        self.db = db
    
    def create(self ,user: User)->User:
        self.db.add(user)
        self.db.flush()
        self.db.refresh(user)
        return user
    
    def get_by_id(self,user_id: int) -> User | None:
        stmt = select(User).where(User.id == user_id)
        return self.db.scalar(stmt)
    
    def get_by_email(self,email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return self.db.scalar(stmt)
    
    def get_all(self,skip: int = 0,limit: int = 10) -> list[User]:
        stmt = select(User).offset(skip).limit(limit)
        return list(self.db.scalars(stmt).all())
    
    def update(self, user: User) -> User:
        self.db.flush()
        self.db.refresh(user)
        return user
    
    def get_role(self,role_id: int) -> Role | None:
        stmt = select(Role).where(Role.id == role_id)
        return self.db.scalar(stmt)
    