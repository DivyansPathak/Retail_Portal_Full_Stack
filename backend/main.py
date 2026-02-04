from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from bson import ObjectId
from typing import List

from models import Product, ProductUpdate, UserLogin, UserRegister, Category
from database import user_collection, product_collection, category_collection
from security import get_password_hash, verify_password

app = FastAPI()

# Enable connection for React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def item_helper(item) -> dict:
    return {
        "id": str(item["_id"]),
        **{k: v for k, v in item.items() if k != "_id"}
    }


@app.post("/signup", status_code=201)
async def register(user: UserRegister):
    if await user_collection.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = user.dict()
    new_user["password"] = get_password_hash(user.password) # Hash it
    
    await user_collection.insert_one(new_user)
    return {"message": "User created successfully"}

@app.post("/login")
async def login(user: UserLogin):
    db_user = await user_collection.find_one({"email": user.email})
    
    # Simple check: Email exists AND Password matches
    if not db_user or not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "message": "Login successful", 
        "username": db_user["username"], 
        "role": db_user["role"],
        "id": str(db_user["_id"])
    }


@app.get("/categories")
async def get_categories():
    categories = []
    async for c in category_collection.find():
        categories.append(item_helper(c))
    return categories

@app.post("/categories", status_code=201)
async def add_category(category: Category):
    # Check duplicate
    if await category_collection.find_one({"name": category.name}):
        raise HTTPException(status_code=400, detail="Category exists")
        
    await category_collection.insert_one(category.dict())
    return {"message": "Category added"}


@app.get("/products")
async def get_products(search: str = "", category: str = ""):
    query = {}
    

    if search:
        query["name"] = {"$regex": search, "$options": "i"} # Case insensitive search
    if category and category != "All":
        query["category"] = category

    products = []
    async for p in product_collection.find(query):
        products.append(item_helper(p))
    return products

@app.get("/products/{name}")
async def get_product_by_id(name: str):
    try:
        product = await product_collection.find_one({"name": name})
        if product:
            return item_helper(product)
    except:
        pass
    raise HTTPException(status_code=404, detail="Product not found")

@app.post("/products", status_code=201)
async def add_product(product: Product):
    result = await product_collection.insert_one(product.dict())
    return {"message": "Product added", "id": str(result.inserted_id)}

@app.put("/products/{id}")
async def update_product(id: str, update_data: ProductUpdate):
   
    data = {k: v for k, v in update_data.dict().items() if v is not None}

    if not data:
        raise HTTPException(status_code=400, detail="No data sent to update")

    result = await product_collection.update_one(
        {"_id": ObjectId(id)}, 
        {"$set": data}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
        
    return {"message": "Product updated"}


@app.delete("/products/{name}")
async def delete_product(name: str):
    result = await product_collection.delete_one({"name": name})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")
        
    return {"message": "Product deleted"}