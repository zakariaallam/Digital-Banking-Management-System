from digital_banking_management_system.transactions.schemas import DepotCreate
from decimal import Decimal

depot = DepotCreate(
    idcompt=1,
    montant=Decimal("500.00"),
    motif="Versment"
)

print(depot.model_dump())

