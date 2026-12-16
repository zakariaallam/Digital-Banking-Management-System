from datetime import datetime , timezone
from sqlalchemy.orm import Mapped , mapped_column 
from sqlalchemy import Integer , DateTime , ForeignKey

from digital_banking_management_system.core.database import Base

class Affectation(Base):
    __tablename__ = "affectations"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        nullable=False
    )
    
    idclient: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )
    
    idgestionnaire: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )
    
    date_affectation: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
        
    )