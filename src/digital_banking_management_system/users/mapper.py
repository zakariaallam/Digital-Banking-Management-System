from digital_banking_management_system.users.models import User , Role
from digital_banking_management_system.users.schemas import UserRepense , RoleRepense


class UserMapper:
    @staticmethod
    def to_response(user: User) -> UserRepense:
        return UserRepense.model_validate(user)
    
    @staticmethod
    def role_to_response(role: Role) -> RoleRepense:
        return RoleRepense.model_validate(role)