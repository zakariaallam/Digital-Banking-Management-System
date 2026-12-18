from sqlalchemy.orm import Session
from sqlalchemy import Select
from digital_banking_management_system.accounts.models import Compte

class CompteRepository:
    def __init__(self,db: Session):
        self.db = db
    
    def create(self,compte: Compte) -> Compte:
        self.db.add(compte)
        self.db.flush()
        self.db.refresh(compte)
        return compte
    
    def get_by_id(self,compte_id: int) -> Compte | None:
        stmt = Select(Compte).where(Compte.id == compte_id)
        return self.db.scalar(stmt)
    
    def get_all(self,skip: int = 0,limit: int = 10 ) -> list[Compte]:
        stmt = Select(Compte).offset(skip).limit(limit)
        return list(self.db.scalars(stmt).all())
    
    def update(self, compte: Compte) -> Compte:
        self.db.flush()
        self.db.refresh(compte)
        return compte
    