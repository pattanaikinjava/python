from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

client = AsyncIOMotorClient(settings.MONGODB_URL)
database = client[settings.DATABASE_NAME]

async def ping_database():
    """Sends a ping command to test the MongoDB Atlas connection."""
    try:
        # The 'ping' command checks server availability and auth credentials
        await client.admin.command('ping')
        return True
    except Exception as e:
        print(f"MongoDB Connection Error: {e}")
        return False

def get_database():
    return database