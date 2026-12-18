from digital_banking_management_system.users.models import (
    User,
    UserStatus,
    RoleName,
)
from digital_banking_management_system.users.mapper import UserMapper

class FakeRole:
    id = 1
    name = RoleName.CLIENT


class FakeUser:
    id = 1
    nom = "Ali"
    prenom = "Amine"
    email = "ali@gmail.com"
    status = UserStatus.ACTIVE
    id_role = 1


user = FakeUser()

result = UserMapper.to_response(user)

print(result.model_dump())