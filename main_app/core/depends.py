from fastapi import Depends

from main_app.services.quote import QuoteService
from main_app.repository.quote import QuoteRepository


def get_quote_repo() -> QuoteRepository:
    """
    Dependency provider for QuoteRepository

    :return: QuoteRepository instance
    """
    return QuoteRepository()


def get_quote_service(
        repo: QuoteRepository = Depends(get_quote_repo)
) -> QuoteService:
    """
    Dependency provider for QuoteService

    :param repo: QuoteRepository instance
    :return: QuoteService instance
    """
    return QuoteService(repo)
