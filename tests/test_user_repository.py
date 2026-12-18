
from digital_banking_management_system.core.database import SessionLocal
from digital_banking_management_system.users.models import User
from digital_banking_management_system.users.repository import UserRepository


db = SessionLocal()

try:
    repository = UserRepository(db)

    user = repository.get_by_id(1)

    if user:
        print("User found:", user.nom, user.email)
    else:
        print("User not found")

finally:
    db.close()
