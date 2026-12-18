from digital_banking_management_system.users.schemas import UserCreate , UserUpdate , UserRepense
from sqlalchemy.orm import Session
from digital_banking_management_system.users.repository import UserRepository
from digital_banking_management_system.users.models import User
from digital_banking_management_system.users.mapper import UserMapper
class UserService:
    
    def __init__(self,db: Session):
        self.repository = UserRepository(db)
        self.db = db
    
    def create_user(self,data: UserCreate) -> UserRepense:
        email = self.repository.get_by_email(data.email)
        
        if email:
            raise ValueError("Eamil already exists")
        role  = self.repository.get_role(data.id_role)
        if role is None:
            raise ValueError("Role not found")
        
        user = User(nom=data.nom,prenom=data.prenom,email=data.email,id_role=data.id_role)
        
        try:
            user = self.repository.create(user)
            self.db.commit()
            self.db.refresh(user)
            return UserMapper.to_response(user)
        except Exception:
            self.db.rollback()
            raise
        
        
    def get_users(self,user_id: int) -> UserRepense:
        
        user = self.repository.get_by_id(user_id)
        
        if user is None:
            raise ValueError("User not found")
        
        return UserMapper.to_response(user)
    
    def get_users(self,skip: int = 0 , limit: int = 10) -> UserRepense:
        users = self.repository.get_all(skip,limit)
        
        return [UserMapper.to_response(user) for user in users]
    