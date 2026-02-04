from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from database import user_collection
from security import get_password_hash, verify_password

app = FastAPI()

# --- MODELS ---
class UserLogin(BaseModel):
    email: str
    password: str

class UserRegister(BaseModel):
    username: str
    email: str
    password: str
    role: str = "customer"

# --- ROUTES ---

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/signup", status_code=201)
async def register(user: UserRegister):
    # 1. Check if user already exists
    existing_user = await user_collection.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # 2. Hash the password (NEVER save plain text)
    hashed_password = get_password_hash(user.password)

    # 3. Save to MongoDB Atlas
    new_user = {
        "username": user.username,
        "email": user.email,
        "password": hashed_password, # Storing the hash
        "role": user.role
    }
    await user_collection.insert_one(new_user)
    return {"message": "User created successfully"}

@app.post("/login")
async def login(user: UserLogin):
    # 1. Find the user
    db_user = await user_collection.find_one({"email": user.email})
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # 2. Check password
    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # 3. Success! (Later we will add JWT token here)
    return {
        "message": "Login successful", 
        "username": db_user["username"], 
        "role": db_user["role"]
    }