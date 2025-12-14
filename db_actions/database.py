# database.py
from pymongo import MongoClient
import os
from dotenv import load_dotenv

# Load environment variables (optional but recommended for security)
load_dotenv()

# Get connection string from environment variables
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')

# Global client instance
client = None

def get_mongo_client():
    """Returns the single, shared MongoClient instance."""
    global client
    if client is None:
        try:
            client = MongoClient(MONGO_URI)
            # Optional: The following line will raise an exception if the server is unreachable
            # client.admin.command('ping') 
            print("MongoDB connected successfully!")
        except Exception as e:
            print(f"Could not connect to MongoDB: {e}")
            raise
    return client

def get_database(db_name='my_database'):
    """Returns a specific database instance from the shared client."""
    return get_mongo_client()[db_name]

def close_mongo_client():
    """Closes the shared client connection."""
    global client
    if client:
        client.close()
        print("MongoDB connection closed.")
        client = None

