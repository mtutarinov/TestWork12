from motor.motor_asyncio import AsyncIOMotorClient
from main_app.core.config import settings

client: AsyncIOMotorClient = AsyncIOMotorClient(settings.DB_URL)
"""
MongoDB asynchronous client instance

Establishes a connection to MongoDB using the configuration settings
"""
