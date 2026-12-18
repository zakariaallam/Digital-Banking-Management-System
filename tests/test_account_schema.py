from digital_banking_management_system.accounts.schema import CompteCreate
from digital_banking_management_system.accounts.models import AccountType

compte = CompteCreate(
    typecompte=AccountType.COURANT
)

print(compte.model_dump())