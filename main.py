from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, List

app = FastAPI()

# --------- MODELOS ---------

class UserCreate(BaseModel):
    nombre: str
    apellido: str
    email: str


class ProductCreate(BaseModel):
    nombre: str
    descripcion: str
    precio: float


class User(UserCreate):
    id: int


class Product(ProductCreate):
    id: int


# --------- "BASE DE DATOS" EN MEMORIA ---------

users_db: Dict[int, User] = {}
products_db: Dict[int, Product] = {}

user_id_counter = 1
product_id_counter = 1


# --------- ENDPOINTS USUARIOS ---------

@app.post("/users/", response_model=User)
def create_user(user: UserCreate):
    global user_id_counter
    
    new_user = User(id=user_id_counter, **user.dict())
    users_db[user_id_counter] = new_user
    
    user_id_counter += 1
    
    return new_user


@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    
    user = users_db.get(user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return user


# --------- ENDPOINTS PRODUCTOS ---------

@app.post("/products/", response_model=Product)
def create_product(product: ProductCreate):
    global product_id_counter
    
    new_product = Product(id=product_id_counter, **product.dict())
    products_db[product_id_counter] = new_product
    
    product_id_counter += 1
    
    return new_product


@app.get("/products/", response_model=List[Product])
def list_products():
    return list(products_db.values())