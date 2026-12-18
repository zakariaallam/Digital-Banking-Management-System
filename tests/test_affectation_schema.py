from digital_banking_management_system.affectations.schemas import AffectationCreate

affectation = AffectationCreate(
    idclient=1,
    idgestionnaire=2
)

print(affectation.model_dump())