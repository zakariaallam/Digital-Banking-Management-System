from pydantic import BaseModel ,ConfigDict,Field
from datetime import datetime
from decimal import Decimal

from digital_banking_management_system.transactions.models import TransactionType

class DepotCreate(BaseModel):
    idcompt: int = Field(gt=0)
    montant: Decimal = Field(gt=0)
    motif: str | None = None


class RetraitCreate(BaseModel):
    idcompt: int = Field(gt=0)
    montant: Decimal = Field(gt=0)
    motif: str | None = None


class VirementCreate(BaseModel):
    idcomptesource: int = Field(gt=0)
    idcompts_destination: int = Field(gt=0)
    montant: Decimal = Field(gt=0)
    motif: str | None = None
    

class TransactionResponse(BaseModel):
    id: int 
    type: TransactionType
    montant: Decimal
    date: datetime
    motif: str | None = None
    
    model_config = ConfigDict(from_attributes=True)