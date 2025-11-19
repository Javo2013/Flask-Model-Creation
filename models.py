from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Float, Date, ForeignKey, Table

db = SQLAlchemy()

# -----------------------------
# Association Table (Many-to-Many)
# -----------------------------
ticket_mechanic = Table(
    "ticket_mechanic",
    db.metadata,
    db.Column("ticket_id", Integer, ForeignKey("service_tickets.id"), primary_key=True),
    db.Column("mechanic_id", Integer, ForeignKey("mechanics.id"), primary_key=True)
)

# -----------------------------
# Customers Table
# -----------------------------
class Customer(db.Model):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(120))
    phone: Mapped[str] = mapped_column(String(20))
    address: Mapped[str] = mapped_column(String(255))

    # Relationship to service tickets
    service_tickets = relationship("ServiceTicket", back_populates="customer")

# -----------------------------
# Service Tickets Table
# -----------------------------
class ServiceTicket(db.Model):
    __tablename__ = "service_tickets"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))

    service_desc: Mapped[str] = mapped_column(String(255))
    VIN: Mapped[str] = mapped_column(String(20))
    service_date: Mapped[str] = mapped_column(Date)
    price: Mapped[float] = mapped_column(Float)

    customer = relationship("Customer", back_populates="service_tickets")
    mechanics = relationship(
        "Mechanic",
        secondary=ticket_mechanic,
        back_populates="service_tickets"
    )

# -----------------------------
# Mechanics Table
# -----------------------------
class Mechanic(db.Model):
    __tablename__ = "mechanics"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(120))
    address: Mapped[str] = mapped_column(String(255))
    salary: Mapped[float] = mapped_column(Float)

    service_tickets = relationship(
        "ServiceTicket",
        secondary=ticket_mechanic,
        back_populates="mechanics"
    )