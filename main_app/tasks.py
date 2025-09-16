import asyncio

from celery import shared_task
from main_app.services.parser import Parser
from main_app.services.quote import QuoteService
from main_app.repository.quote import QuoteRepository
from main_app.core.config import settings

@shared_task
def parse_save_quotes():
    """
    Asynchronous task to parse and save quotes from external source.
    Fetches quotes using Parser, then saves them to the database via QuoteService.
    """
    parser = Parser(settings.PARSE_URL)
    quotes = asyncio.run(parser.get_all_quotes())
    quote_repo = QuoteRepository()
    quote_service = QuoteService(quote_repo)
    asyncio.run(quote_service.save_quotes(quotes))
