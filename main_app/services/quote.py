from typing import List, Optional
from pymongo.errors import PyMongoError
from main_app.core.logger import get_logger
from main_app.repository.quote import QuoteRepository
from main_app.schemas.quote import QuoteModel


class QuoteService:
    """
    Service class for handling quote operations
    """

    def __init__(self, repo: QuoteRepository):
        """
        Initializes service with quote repository

        :param repo: QuoteRepository instance
        """
        self.logger = get_logger(__name__)
        self.repo = repo

    async def save_quotes(self, quotes: List[QuoteModel]) -> None:
        """
        Saves multiple quotes to the database

        :param quotes: List of QuoteModel objects to save
        :raises PyMongoError: if database operation fails
        """
        try:
            self.logger.info(f"Attempting to save {len(quotes)} quotes")
            await self.repo.create_many(quotes)
            self.logger.info("Quotes saved successfully")
        except PyMongoError as e:
            self.logger.error(f"Failed to save quotes: {str(e)}")
            raise

    async def list(
            self,
            author: Optional[str] = None,
            tag: Optional[str] = None
    ) -> List[QuoteModel]:
        """
        Retrieves quotes with optional filtering by author and tag

        :param author: Optional author name to filter by
        :param tag: Optional tag to filter by
        :return: List of QuoteModel objects
        :raises PyMongoError: if database operation fails
        """
        filters = {}

        if author:
            filters['author'] = author
            self.logger.debug(f"Filtering by author: {author}")

        if tag:
            filters['tags'] = {'$in': [tag]}
            self.logger.debug(f"Filtering by tag: {tag}")

        try:
            self.logger.info("Fetching quotes from database")
            result = await self.repo.get_list(filters)
            self.logger.info(f"Retrieved {len(result or [])} quotes")
            return result
        except PyMongoError as e:
            self.logger.error(f"Failed to retrieve quotes: {str(e)}")
            raise

