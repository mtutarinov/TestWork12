from datetime import datetime
from typing import List
import aiohttp
from bs4 import BeautifulSoup

from main_app.core.logger import get_logger
from main_app.schemas.quote import QuoteModel


class Parser:
    """
    Class for parsing quotes from a website
    """

    def __init__(self, url: str):
        """
        Initializes parser with base URL

        :param url: Base URL of the website to parse
        """
        self._url = url
        self._logger = get_logger(__name__)

    async def fetch_page(self, session: aiohttp.ClientSession, url: str) -> str:
        """
        Fetches HTML content of a page asynchronously

        :param session: aiohttp ClientSession instance
        :param url: URL of the page to fetch
        :return: HTML content of the page
        """
        try:
            self._logger.info(f"Fetching page: {url}")
            async with session.get(url) as response:
                response.raise_for_status()
                return await response.text()
        except Exception as e:
            self._logger.error(f"Failed to fetch page {url}: {str(e)}")
            return ""

    async def parse_quotes(self, html: str) -> List[QuoteModel]:
        """
        Parses quotes from HTML content

        :param html: HTML content to parse
        :return: List of parsed QuoteModel objects
        """
        self._logger.debug("Parsing quotes from HTML")
        soup = BeautifulSoup(html, 'html.parser')
        quotes = []

        for quote_block in soup.find_all('div', class_='quote'):
            author = quote_block.find('small', class_='author').text
            quote_text = quote_block.find('span', class_='text').text
            tags = [tag.text for tag in quote_block.find_all('a', class_='tag')]

            quotes.append(QuoteModel(
                author=author,
                quote=quote_text,
                tags=tags,
                date_added=datetime.now()
            ))

        self._logger.debug(f"Parsed {len(quotes)} quotes")
        return quotes

    async def get_all_quotes(self) -> List[QuoteModel]:
        """
        Retrieves all quotes from all pages of the website

        :return: List of all parsed QuoteModel objects
        """
        self._logger.info("Starting to fetch all quotes")
        async with aiohttp.ClientSession() as session:
            all_quotes = []
            page_number = 1

            while True:
                url = f"{self._url}/page/{page_number}"
                html = await self.fetch_page(session, url)

                if not html:
                    break

                quote_page = await self.parse_quotes(html)
                all_quotes.extend(quote_page)

                soup = BeautifulSoup(html, 'html.parser')
                next_button = soup.find('li', class_='next')

                if not next_button:
                    break

                page_number += 1
                self._logger.debug(f"Processing page {page_number}")

            self._logger.info(f"Total quotes fetched: {len(all_quotes)}")
            return all_quotes
