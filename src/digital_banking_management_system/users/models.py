import enum

from sqlalchemy import String, Integer, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from digital_banking_management_system.core.database import Base
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from digital_banking_management_system.accounts.models import Compte 


class RoleName(str,enum.Enum):
    CLIENT = "CLIENT",
    GESTIONNAIRE = "GESTIONNAIRE",
    ADMIN = "ADMIN"
    
class UserStatus(str,enum.Enum):
    ACTIVE = "ACTIVE",
    BLOQUE = "BLOQUE"
    
class Role(Base):
    __tablename__ = "roles"
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    name: Mapped[RoleName] = mapped_column(
        Enum(RoleName,name="role_name",native_enum=False),
        unique=True,
        nullable=False
    )
    
    users: Mapped[list['User']] = relationship(back_populates="role")
    

class User(Base):
    __tablename__ = "users"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    
    nom: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    
    prenom: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )
    
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True
    )
    
    status: Mapped[UserStatus] = mapped_column(
        Enum(UserStatus,name="user_status",native_enum=False),
        default=UserStatus.ACTIVE,
        nullable=False
    )
    
    id_role: Mapped[int] = mapped_column(
        ForeignKey("roles.id"),
        nullable=False
    )
    
    role: Mapped["Role"] = relationship(back_populates="users")

    comptes: Mapped[list['Compte']] = relationship(back_populates="users")