from fastapi import FastAPI, HTTPExeption
app = FastAPI(title="MyShop", version="0.0.1")

shop_db ={
    0 : {
        "name" : "Шампунь",
        "quantity": 3,
        "price" : 100
    },
    1 : {
        "name" : "Пицца",
        "quantity": 30,
        "price" : 500
    },
    2 : {
        "name" : "Вода",
        "quantity": 10,
        "price" : 50
    },
}



@app.get("/" , tags=["Магазин"])
async def home():
    return {"data" : "Welcome to my Shop"}

@app.get("/products/" , tags=["Товары"])
async def get_products():
    return {"data" : shop_db}

@app.get("/products/{id}" , tags=["Товары"])
async def get_product(id: int):
    if shop_db.get(id, None):
        return {"data" : shop_db[id]}
    else:
        raise HTTPExeption(status_code = 404, detil="Товара не существует")