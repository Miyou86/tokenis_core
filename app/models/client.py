from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.db.database import Base


class Client(Base):
    """
    Modelo Client
    Representa a una empresa / cliente del sistema
    """

    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, index=True, nullable=False)

    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relación 1 a N: un cliente puede tener muchas cuentas
    accounts = relationship(
        "Account",
        back_populates="client",
        cascade="all, delete-orphan"
    )
