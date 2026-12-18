from digital_banking_management_system.users.schemas import UserCreate

user = UserCreate(
    nom="Ali",
    prenom="Amine",
    email="ali",
    id_role=1
)

print(user.model_dump())