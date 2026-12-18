from fastapi import  APIRouter , Depends

from sqlalchemy.orm import Session

from digital_banking_management_system.core.database import get_db
from digital_banking_management_system.users.service import UserService
from digital_banking_management_system.users.schemas import UserCreate , UserRepense

router = APIRouter(
    prefix="/users",
    tags=['Users']
)

@router.post("/",response_model=UserRepense,status_code=201)
def create_user(data:UserCreate,db: Session = Depends(get_db)):
    service = UserService(db)
    return service.create_user(data)