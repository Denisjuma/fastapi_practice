from db_connection import Base, session
from sqlalchemy import Column, Integer, String, Float
class Products(Base):
    __tablename__ =  "Products"

    product_id = Column(Integer, primary_key=True, index= True)
    product_name = Column(String)
    product_price = Column(Float)


    
        


