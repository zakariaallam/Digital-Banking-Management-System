from sqlalchemy.orm import Mapped , mapped_column , relationship
from sqlalchemy import Integer , String , DateTime , Numeric,Enum , ForeignKey
from decimal import Decimal
from datetime import datetime , timezone
import enum
from digital_banking_management_system.core.database import Base


class TransactionType(str, enum.Enum):
    DEPOT = "DEPOT"
    RETRAIT = "RETRAIT"
    VIREMENT = "VIREMENT"
    
    
class Transaction(Base):
    __tablename__ = "transactions"
    
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        nullable=False
    )
    
    
    type: Mapped[TransactionType] = mapped_column(
        Enum(TransactionType, native_enum=False),
        nullable=False
    )

    montant: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False
    )

    date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    motif: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )
    
    depot: Mapped["Depot | None"] = relationship(back_populates="transaction",uselist=False)
    
    retrait: Mapped["Retrait | None"] = relationship(back_populates="transaction",uselist=False)
    
    virement: Mapped["Virement | None"] = relationship(back_populates="transaction",uselist=False)
    

class Depot(Base):
    __tablename__ = "depots"
    
    idtransaction: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True
    )
    
    idcompt: Mapped[int] = mapped_column(
        ForeignKey("comptes.id"),
        nullable=False
    )
    
    transaction: Mapped["Transaction"] = relationship(back_populates="depot")

class Retrait(Base):
    __tablename__ = "retraits"
    
    
    idtransaction: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True
    )

    idcompte: Mapped[int] = mapped_column(
        ForeignKey("comptes.id"),
        nullable=False
    )

    transaction: Mapped["Transaction"] = relationship(
        back_populates="retrait"
    )

class Virement(Base):
    __tablename__ = "virements"
    
    idtransaction: Mapped[int] = mapped_column(
        ForeignKey("transactions.id"),
        primary_key=True
    )

    idcomptesource: Mapped[int] = mapped_column(
        ForeignKey("comptes.id"),
        nullable=False
    )
    
    idcompts_destination: Mapped[int] = mapped_column(
        ForeignKey("comptes.id"),
        nullable=False
    )
    
    transaction: Mapped["Transaction"] = relationship(back_populates="virement")