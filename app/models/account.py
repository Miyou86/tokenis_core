from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from app.db.database import Base


class Account(Base):
    """
    Modelo Account
    Representa una cuenta financiera asociada a un cliente
    """

    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)

    # FK → clients.id
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)

    name = Column(String(100), nullable=False)
    type = Column(String(50), nullable=False)      # bank | wallet | internal
    currency = Column(String(10), nullable=False)  # ARS | USD | EUR

    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relación inversa
    client = relationship("Client", back_populates="accounts")
