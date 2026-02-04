from motor.motor_asyncio import AsyncIOMotorClient
import certifi
import os

MONGO_URI = "mongodb+srv://beehicoding_db_user:uJL9qrLs6SuL4dkQ@cluster0.xe8ldgr.mongodb.net/?appName=Cluster0"

client = AsyncIOMotorClient(MONGO_URI, tlsCAFile=certifi.where())
db = client.hcl_retail_db 
user_collection = db.get_collection("users")
product_collection = db.get_collection("products")
category_collection = db.get_collection("categories")