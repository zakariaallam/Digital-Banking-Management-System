
from digital_banking_management_system.accounts.schemas import CompteCreate , CompteResponse 
from digital_banking_management_system.accounts.repository import CompteRepository
from digital_banking_management_system.accounts.mapper import CompteMapper
from digital_banking_management_system.accounts.models import Compte
from sqlalchemy.orm import Session
class CompteService:
    def __init__(self,db: Session):
        self.repository = CompteRepository()
        self.db = db
        
    
    def create_compte(self,data: CompteCreate) -> CompteResponse:
        compte = Compte(numerocompte=data.numerocompte,solde=data.solde,typecompte=data.typecompte,iduser=data.iduser)
        
        try:
            compte = self.repository.create(compte)
            self.db.commit()
            self.db.refresh(compte)
            return CompteMapper.compte_to_response(compte)
        except:
            self.db.rollback()
            raise
        
    def get_compte(self,compte_id: int ) -> CompteResponse:
        compte = self.repository.get_by_id(compte_id)
        
        if compte is None:
            raise ValueError("Compte not found")
        
        return CompteMapper.compte_to_response(compte)
    
    def get_comptes(self,skip: int , limit: int ) -> CompteResponse:
        comptes  = self.repository.get_all(skip,limit)
        
        return [CompteMapper.compte_to_response(compte) for compte in comptes]