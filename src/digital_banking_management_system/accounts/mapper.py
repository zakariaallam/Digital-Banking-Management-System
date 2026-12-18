from digital_banking_management_system.accounts.models import Compte
from digital_banking_management_system.accounts.schemas import CompteResponse

class CompteMapper:
    @staticmethod
    def compte_to_response(compte: Compte) -> CompteResponse:
        return CompteResponse.model_validate(compte)