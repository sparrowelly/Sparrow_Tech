from pymongo import MongoClient
from datetime import datetime
import os
mongo_uri = os.environ.get("MONGO_URI", "mongodb://localhost:27017/sparrow_tech_db")
client = MongoClient(mongo_uri)
db = client['sparrow_tech_db']
users = db['users']

def create_user(username, password):
    user = {
        "username": username,
        "password": password,
        "usd_balance": 10000,
        "crypto": {},
        "forex": {},
        "transactions": [],
        "created_at": datetime.now()
    }
    return users.insert_one(user)

def get_user(username):
    return users.find_one({"username": username})

def update_user(username, data):
    users.update_one({"username": username}, {"$set": data})
