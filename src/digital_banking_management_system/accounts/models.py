from sqlalchemy.orm import Mapped , mapped_column ,relationship
from digital_banking_management_system.core.database import Base
from sqlalchemy.orm import Mapped , mapped_column ,relationship
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from digital_banking_management_system.users.models import User 
from sqlalchemy import Integer ,ForeignKey,String,Numeric,Enum,DateTime,UniqueConstraint
from decimal import Decimal
import enum
from datetime import datetime , timezone
class AccountType(str,enum.Enum):
    COURANT = "COURANT"
    EPARGNE = "EPARGNE"

class AccountStatus(str,enum.Enum):
    ACTIF = "ACTIF"
    BLOQUE = "BLOQUE"

class Compte(Base):
    __tablename__ = "comptes"
    
   
    __table_args__ = (
        UniqueConstraint(
            "iduser",
            "typecompte",
            name="uq_compte_user_type"
        ),
    )

    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )
    
    numerocompte: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        index=True,
        nullable=False
    )
    
    soled: Mapped[Decimal] = mapped_column(
        Numeric(15,2),
        default=Decimal("0.00"),
        nullable=False
    )
    
    typecompte: Mapped[AccountType] = mapped_column(
        Enum(AccountType,native_enum=False),
        nullable=False
    )
    
    status: Mapped[AccountStatus] = mapped_column(
        Enum(AccountStatus,native_enum=False),
        default=AccountStatus.ACTIF
    )
    
    dateouverture: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    
    iduser: Mapped[int]  = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )
    
    
    user: Mapped['User'] = relationship(back_populates="comptes")