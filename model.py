from sqlalchemy import String, Float, Integer, Column, ForeignKey, DateTime
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base
import uuid
from enum import Enum

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"

class User(Base):
    __tablename__="user"

    userId: Mapped[str] = mapped_column(String, primary_key=True, unique=True, default=lambda : str(uuid.uuid4()))
    full_name = Column(String, nullable=False)
    username = Column(String, nullable=False)
    role = Column(String, default=lambda: str("admin"))
    email = Column(String, nullable=False, primary_key=True)
    password: Mapped[str] = mapped_column(String, nullable=False, primary_key=True)
    cart = relationship("Cart",back_populates="user")
    

class Product(Base):
    __tablename__="product"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False)
    description = Column(String, nullable=False)
    cart = relationship("Cart", back_populates="product")  

class Cart(Base):
    __tablename__ = "cart"

    id =Column(Integer, primary_key=True)
    userId = Column(String, ForeignKey("user.userId"), nullable=False)
    product_id = Column(Integer, ForeignKey("product.id"), nullable=False)
    qty = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=lambda: str(datetime.now()))

    user = relationship("User", back_populates="cart")
    product = relationship("Product", back_populates="cart")