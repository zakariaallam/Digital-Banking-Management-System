from pydantic import BaseModel , ConfigDict , EmailStr , Field
from digital_banking_management_system.users.models import (RoleName,UserStatus)

class UserBase(BaseModel):
    nom: str  = Field(min_length=2,max_length=100)
    prenom: str = Field(min_length=2,max_length=100)
    email: EmailStr

class UserCreate(UserBase):
    id_role: int = Field(gt=0)
    

class UserUpdate(BaseModel):
    nom: str | None = Field(min_length=2,max_length=100,default=None)
    prenome: str | None = Field(min_length=2,max_length=100,default=None)
    email: EmailStr | None = None
    status: UserStatus | None = None
    
class UserRepense(UserBase):
    id: int
    status: UserStatus
    id_role: int
    
    model_config = ConfigDict(from_attributes=True)
    
class RoleRepense(BaseModel):
    id: int 
    name: RoleName
    
    model_config = ConfigDict(from_attributes=True)