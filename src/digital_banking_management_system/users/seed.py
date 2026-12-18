from digital_banking_management_system.core.database import SessionLocal
from digital_banking_management_system.users.models import Role , RoleName
import digital_banking_management_system.models_loader

def seed_roles():
    db = SessionLocal()
    
    try:
        for role_name in RoleName:
            exist_role = db.query(Role).filter(
                Role.name == role_name
            ).first()
            if exist_role is None:
                db.add(Role(name=role_name))

        db.commit()
        print("Roles created successfully")
        
    except:
        db.rollback()
        raise
    
    finally:
        db.close()

if __name__ == "__main__":
    seed_roles()