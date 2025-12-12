from pydantic import BaseModel
class products(BaseModel):
    product_id: int
    product_name: str
    product_price: float


    def __init__(
            self, 
            product_id: int,
              product_name: str, 
              product_price: float
    )->None:
        super().__init__(
        product_id = product_id,
        product_name = product_name,
        product_price = product_price,
        )
