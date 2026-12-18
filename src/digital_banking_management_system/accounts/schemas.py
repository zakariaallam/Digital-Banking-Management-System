from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from digital_banking_management_system.accounts.models import (
    AccountType,
    AccountStatus,
)

class CompteCreate(BaseModel):
    typecompte: AccountType 
    

class CompteResponse(BaseModel):
    id: int
    numerocompte: str
    solde: Decimal
    typecompte: AccountType
    status: AccountStatus
    dateouverture: datetime
    iduser: int

    model_config = ConfigDict(from_attributes=True)
    
    
class CompteUpdateStatus(BaseModel):
    status: AccountStatus