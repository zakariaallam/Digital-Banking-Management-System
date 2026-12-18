from fastapi import APIRouter , Depends
from digital_banking_management_system.accounts.schemas import CompteResponse , CompteCreate
from digital_banking_management_system.accounts.service import CompteService
from sqlalchemy.orm import Session
from digital_banking_management_system.core.database import get_db
router = APIRouter(
    prefix="/compte",
    tags= ["Comptes"]
)

@router.post("/",response_model=CompteResponse,status_code=201)
def create_compte(data: CompteCreate , db: Session = get_db()):
    service = CompteService(db)
    return service.create_compte(data)

