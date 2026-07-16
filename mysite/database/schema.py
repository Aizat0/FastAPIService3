from pydantic import BaseModel

class CartInputSchema(BaseModel):
    user: int

class CartOutSchema(BaseModel):
    id: int
    user: int
    class Config:
        from_attributes = True

class CartItemInputSchema(BaseModel):
    cart_id: int
    product: int
    quantity: int = 1

class CartItemOutSchema(BaseModel):
    id: int
    cart: CartInputSchema
    product: int
    quantity: int
    class Config:
        from_attributes = True