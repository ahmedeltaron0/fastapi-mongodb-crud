from pymongo import MongoClient
from app.core.config import settings

client = MongoClient(settings.MONGODB_URI)

database = client[settings.DATABASE_NAME]
try:
    client.admin.command('ping')
    print("✅ MongoDB connected successfully!")
except Exception as e:
    print(f"❌ Error connecting to MongoDB: {e}")  