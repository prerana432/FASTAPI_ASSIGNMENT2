from fastapi import FastAPI

app = FastAPI()

products = [
    {"name": "Wireless Mouse", "price": 499},
    {"name": "USB Hub", "price": 799},
    {"name": "Keyboard", "price": 299}
]

@app.get("/products/filter")
def filter_products(min_price: int = 0):
    result = []

    for product in products:
        if product["price"] >= min_price:
         result.append(product)

    return result