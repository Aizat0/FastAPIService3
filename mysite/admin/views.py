from sqladmin import ModelView
from mysite.database.models import Cart, CartItem

class CartAdmin(ModelView, model=Cart):
    column_list = [Cart.id, Cart.user]

class CartItemAdmin(ModelView, model=CartItem):
    column_list = [CartItem.id, CartItem.product, CartItem.quantity]
