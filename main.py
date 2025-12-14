from fastapi import FastAPI, Depends
#from models import products
from db_model import Products 
from sqlalchemy.orm import Session
from db_connection import *

app = FastAPI()
# greeting
@app.get('/')
def greeting():
    return ('message: Hello, world')

# create table
Base.metadata.create_all(bind=engine)



# get all data
@app.get('/products')
def get_all_products( db: Session = Depends(get_db)):
    product  = db.query(Products).all()
    return product

# get single data
@app.get('/product/{product_id}')
def get_single_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Products).filter(Products.product_id == Products.product_id).first()
    for prod in product:
        if prod.product_id == product_id:
            return product[product_id -1]
    return 'product not found'

# Add data
@app.post('/add_product')
def add_product(product_name: str, product_price:float ,db: Session = Depends(get_db)):
    product = Products(product_name=product_name,product_price= product_price )
    product = db.add(product)
    db.commit()
    return 'product added successfully'
   

# update data
@app.put('/product')
def update_product(product_id: int, product_name: str, product_price: float, db: Session = Depends(get_db)):
    product = db.query(Products).filter(Products.product_id == product_id).first()
    if not product:
       return 'product not updated'
    product.product_name = product_name
    product.product_price = product_price
    db.commit()
    return product
   

# Delete data
@app.delete('/product')
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Products).filter(Products.product_id == product_id).first()
    if product:
        db.delete(product)
        db.commit()
        return product
    return 'product not found'
           
           


# product = [
#     products(product_id=1, product_name="Laptop", product_price=999.99),
#     products(product_id=2, product_name="Smartphone", product_price=499.99),
#     products(product_id=3, product_name="Tablet", product_price=299.99) 
# ]