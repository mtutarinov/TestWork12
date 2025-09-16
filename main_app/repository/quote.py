from typing import List, Optional, Dict
from pymongo.errors import PyMongoError

from main_app.database.mongo_db import client
from main_app.core.logger import get_logger
from main_app.core.config import settings
from main_app.schemas.quote import QuoteModel


class QuoteRepository:
    """
    Repository class for handling quote operations in MongoDB
    """

    def __init__(self):
        """
        Initializes MongoDB client and sets up database connection
        """
        self.client = client
        self.logger = get_logger(__name__)
        self.db = self.client[settings.DB_NAME]
        self.collection = self.db["quote"]

    async def create_many(self, quotes: List[QuoteModel]) -> bool:
        """
        Inserts multiple quote documents into the MongoDB collection

        :param quotes: List of QuoteModel objects to be inserted
        :return: True if all documents were successfully inserted
        :raises PyMongoError: if any database error occurs during insertion
        """
        try:
            documents = [quote.model_dump() for quote in quotes]
            await self.collection.insert_many(documents)
            return True
        except PyMongoError as e:
            self.logger.error(f"MongoDB error while creating quotes: {str(e)}")
            raise

    async def get_list(
            self,
            filters: Optional[Dict] = None
    ) -> Optional[List[QuoteModel]]:
        """
        Retrieves a list of quotes from the MongoDB collection with optional filtering

        :param filters: Optional dictionary of query filters
        :return: List of QuoteModel objects if found, otherwise None
        :raises PyMongoError: if any database error occurs during retrieval
        """
        query = filters or {}
        try:
            cursor = self.collection.find(query)
            documents = await cursor.to_list(length=None)

            if not documents:
                return None
            quotes = [QuoteModel(**doc) for doc in documents]
            return quotes
        except PyMongoError as e:
            self.logger.error(f"General MongoDB error occurred: {str(e)}")
            raise
