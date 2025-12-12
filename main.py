from fastapi import FastAPI
from models import products

app = FastAPI()
# greeting
@app.get('/')
def greeting():
    return ('message: Hello, world')

# get all data
@app.get('/products')
def get_all_products():
    return product

# get single data
@app.get('/product/{product_id}')
def get_single_product(product_id: int):
    for prod in product:
        if prod.product_id == product_id:
            return product[product_id -1]
    return 'product not found'

# Add data
@app.post('/add_product')
def add_product(products:products):
    product.append(products)
    return product

# update data
@app.put('/product')
def update_product(product_id: int, products:products):
    for i in range(len(product)):
        if product[i].product_id == product_id:
            product[i] = products
            print(product[i].product_id)
            return 'product updated successfuly'
    return 'product not updated'

# Delete data
@app.delete('/product')
def delete_product(product_id: int):
    for prod in product:
        if prod.product_id == product_id:
            del prod.product_id
            return 'product deleted successfuly'
    return 'product not found'
           
           


product = [
    products(product_id=1, product_name="Laptop", product_price=999.99),
    products(product_id=2, product_name="Smartphone", product_price=499.99),
    products(product_id=3, product_name="Tablet", product_price=299.99) 
]