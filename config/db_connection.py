from pymongo import MongoClient

def get_database():
    client = MongoClient("mongodb+srv://khoadang:123@cluster0.tosotys.mongodb.net")
    return client["ecommerce_analysis"]
