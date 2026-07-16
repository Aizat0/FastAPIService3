from .db import Base
from sqlalchemy import Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List

class Cart(Base):
    __tablename__ = 'cart'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user: Mapped[int] = mapped_column(Integer, unique=True)
    items: Mapped[List['CartItem']] = relationship(back_populates='cart',cascade='all, delete-orphan')

    def __str__(self):
        return str(self.user)

class CartItem(Base):
    __tablename__ = 'cart_item'
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cart_id: Mapped[int] = mapped_column(ForeignKey('cart.id'))
    product: Mapped[int] = mapped_column(Integer)
    quantity: Mapped[int] = mapped_column(Integer, default=1)
    cart: Mapped['Cart'] = relationship(back_populates='items')

    def __str__(self):
        return f'{self.product}, {self.quantity}'